# TargetMarkersComponent runtime API

- Module: TargetMarkersComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:51Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### TargetMarkersComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AreaMarkersController", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "Math", 
    "TargetMarkersComponent", 
    "TriggersManager", 
    "absolute_import", 
    "dependency", 
    "listvalues", 
    "viewitems"
  ]
}

### TargetMarkersComponent.AreaMarkersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_isMarkerActuallyVisibleImpl", 
    "_tickUpdate", 
    "getControllerID", 
    "getPluginID", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "sessionProvider", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
  ]
}

### TargetMarkersComponent.AreaMarkersController._isMarkerActuallyVisibleImpl

- Kind: method
- Signature: (self, marker, distanceToArea)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController._tickUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController.getPluginID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController.isMarkerActuallyVisible

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController.removeAllMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.AreaMarkersController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

### TargetMarkersComponent.DynamicScriptComponent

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

### TargetMarkersComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

### TargetMarkersComponent.IBattleSessionProvider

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

### TargetMarkersComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

### TargetMarkersComponent.TargetMarkersComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_createInvisibleMarker", 
    "_createMarker", 
    "_createVisibleMarker", 
    "_deleteMarker", 
    "_deleteMarkerBySettingId", 
    "_getSettingId", 
    "_onAvatarReady", 
    "_removeMarker", 
    "addMarker", 
    "onDestroy", 
    "onTriggerActivated", 
    "removeMarkers", 
    "sessionProvider"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "TriggersManager.ITriggerListener"
  ]
}

### TargetMarkersComponent.TargetMarkersComponent._createInvisibleMarker

- Kind: method
- Signature: (self, vehicleId, settings, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent._createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent._createVisibleMarker

- Kind: method
- Signature: (self, vehicleId, settings, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent._deleteMarker

- Kind: method
- Signature: (self, targetId, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent._deleteMarkerBySettingId

- Kind: method
- Signature: (self, targetId, settingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent._getSettingId

- Kind: method
- Signature: (self, targetId, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent._removeMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent.addMarker

- Kind: method
- Signature: (self, markerSetting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent.onTriggerActivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.TargetMarkersComponent.removeMarkers

- Kind: method
- Signature: (self, markerSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

### TargetMarkersComponent.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TargetMarkersComponent.viewitems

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

- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController._isMarkerActuallyVisibleImpl (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController._tickUpdate (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController.getControllerID (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController.getPluginID (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController.isMarkerActuallyVisible (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController.removeAllMarkers (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController.spaceLoadCompleted (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController.startControl (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — DECLARES_METHOD → TargetMarkersComponent.AreaMarkersController.stopControl (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController (Runtime class __bases__)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_METHOD → TargetMarkersComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_METHOD → TargetMarkersComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_METHOD → TargetMarkersComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_METHOD → TargetMarkersComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_PROPERTY → TargetMarkersComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_PROPERTY → TargetMarkersComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_PROPERTY → TargetMarkersComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- TargetMarkersComponent.DynamicScriptComponent — DECLARES_PROPERTY → TargetMarkersComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TargetMarkersComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.start (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_METHOD → TargetMarkersComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_PROPERTY → TargetMarkersComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_PROPERTY → TargetMarkersComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_PROPERTY → TargetMarkersComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_PROPERTY → TargetMarkersComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_PROPERTY → TargetMarkersComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider — DECLARES_PROPERTY → TargetMarkersComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._createInvisibleMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._createMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._createVisibleMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._deleteMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._deleteMarkerBySettingId (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._getSettingId (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._onAvatarReady (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent._removeMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent.addMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent.onDestroy (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent.onTriggerActivated (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — DECLARES_METHOD → TargetMarkersComponent.TargetMarkersComponent.removeMarkers (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent — INHERITS → TriggersManager.ITriggerListener (Runtime class __bases__)
- TargetMarkersComponent.TargetMarkersComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TargetMarkersComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- TargetMarkersComponent — IMPORTS → Math (Runtime module namespace reference)
- TargetMarkersComponent — IMPORTS → TriggersManager (Runtime module namespace reference)
- TargetMarkersComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:51Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 73 relationships.
