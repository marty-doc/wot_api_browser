# TargetDesignatorTeamController runtime API

- Module: TargetDesignatorTeamController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:51Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### TargetDesignatorTeamController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LocationMarkerSubType", 
    "TargetDesignatorTeamController", 
    "Vector3", 
    "_UNSPOTTED_MARKER_HIT", 
    "_debug", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### TargetDesignatorTeamController.DynamicScriptComponent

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

### TargetDesignatorTeamController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.IBattleSessionProvider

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

### TargetDesignatorTeamController.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.LocationMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTENTION_TO_MARKER_SUBTYPE", 
    "FLAG_POINT_SUBTYPE", 
    "GOING_TO_MARKER_SUBTYPE", 
    "NAVIGATION_POINT_SUBTYPE", 
    "PREBATTLE_WAYPOINT_SUBTYPE", 
    "SHOOTING_POINT_SUBTYPE", 
    "SPG_AIM_AREA_SUBTYPE", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER_HIT", 
    "VEHICLE_SPOTPOINT_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### TargetDesignatorTeamController.TargetDesignatorTeamController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TargetDesignatorTeamController__updateMarkers", 
    "onDestroy", 
    "session", 
    "set_unspottedMarkers"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### TargetDesignatorTeamController.TargetDesignatorTeamController._TargetDesignatorTeamController__updateMarkers

- Kind: method
- Signature: (self, oldMarkers, newMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.TargetDesignatorTeamController"
}

### TargetDesignatorTeamController.TargetDesignatorTeamController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.TargetDesignatorTeamController"
}

### TargetDesignatorTeamController.TargetDesignatorTeamController.set_unspottedMarkers

- Kind: method
- Signature: (self, oldMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.TargetDesignatorTeamController"
}

### TargetDesignatorTeamController.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### TargetDesignatorTeamController.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController._UNSPOTTED_MARKER_HIT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "chat_commands_consts.LocationMarkerSubType"
}

### TargetDesignatorTeamController._debug

- Kind: function
- Signature: (self, msg, *args, **kwargs)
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

- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent._isValid (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent.keyName (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.exit (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.start (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.stop (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.invitations (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.shared (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetDesignatorTeamController.LocationMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- TargetDesignatorTeamController.TargetDesignatorTeamController — DECLARES_METHOD → TargetDesignatorTeamController.TargetDesignatorTeamController._TargetDesignatorTeamController__updateMarkers (Runtime class dictionary)
- TargetDesignatorTeamController.TargetDesignatorTeamController — DECLARES_METHOD → TargetDesignatorTeamController.TargetDesignatorTeamController.onDestroy (Runtime class dictionary)
- TargetDesignatorTeamController.TargetDesignatorTeamController — DECLARES_METHOD → TargetDesignatorTeamController.TargetDesignatorTeamController.set_unspottedMarkers (Runtime class dictionary)
- TargetDesignatorTeamController.TargetDesignatorTeamController — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.angle (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.cross2D (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.distSqrTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.distTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.dot (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.flatDistSqrTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.flatDistTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.getVector (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.isZero (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.list (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.normalise (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.scale (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.set (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.setPitchYaw (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.setVector (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.signedAngle (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.tuple (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.isReference (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.length (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.lengthSquared (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.pitch (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.x (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.y (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.yaw (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.z (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- TargetDesignatorTeamController — EXPOSES_RUNTIME_INSTANCE → chat_commands_consts.LocationMarkerSubType (Instance found in module global namespace)
- TargetDesignatorTeamController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- TargetDesignatorTeamController — IMPORTS → logging (Runtime module namespace reference)
- TargetDesignatorTeamController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:51Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 80 relationships.
