# Radar runtime API

- Module: Radar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:32Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### Radar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "Radar", 
    "Vector3", 
    "absolute_import", 
    "dependency"
  ]
}

### Radar.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Radar.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

### Radar.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

### Radar.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

### Radar.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

### Radar.IBattleSessionProvider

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

### Radar.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.IBattleSessionProvider"
}

### Radar.Radar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Radar__dynObjectsCache", 
    "_Radar__playEffect", 
    "_Radar__sessionProvider", 
    "activatePatrickEffect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "refreshRadar", 
    "set_radarReadinessTime", 
    "set_radarReady"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### Radar.Radar._Radar__playEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.activatePatrickEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.refreshRadar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.set_radarReadinessTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.set_radarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Radar.Radar"
}

### Radar.Vector3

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

### Radar.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Radar.Vector3"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Radar.IBattleDynamicObjectsCache — DECLARES_METHOD → Radar.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache — DECLARES_METHOD → Radar.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache — DECLARES_METHOD → Radar.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache — DECLARES_METHOD → Radar.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.exit (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.start (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.stop (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_METHOD → Radar.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Radar.IBattleSessionProvider — DECLARES_PROPERTY → Radar.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Radar.IBattleSessionProvider — DECLARES_PROPERTY → Radar.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Radar.IBattleSessionProvider — DECLARES_PROPERTY → Radar.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Radar.IBattleSessionProvider — DECLARES_PROPERTY → Radar.IBattleSessionProvider.invitations (Runtime property descriptor)
- Radar.IBattleSessionProvider — DECLARES_PROPERTY → Radar.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Radar.IBattleSessionProvider — DECLARES_PROPERTY → Radar.IBattleSessionProvider.shared (Runtime property descriptor)
- Radar.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Radar.Radar — DECLARES_METHOD → Radar.Radar._Radar__playEffect (Runtime class dictionary)
- Radar.Radar — DECLARES_METHOD → Radar.Radar.activatePatrickEffect (Runtime class dictionary)
- Radar.Radar — DECLARES_METHOD → Radar.Radar.onEnterWorld (Runtime class dictionary)
- Radar.Radar — DECLARES_METHOD → Radar.Radar.onLeaveWorld (Runtime class dictionary)
- Radar.Radar — DECLARES_METHOD → Radar.Radar.refreshRadar (Runtime class dictionary)
- Radar.Radar — DECLARES_METHOD → Radar.Radar.set_radarReadinessTime (Runtime class dictionary)
- Radar.Radar — DECLARES_METHOD → Radar.Radar.set_radarReady (Runtime class dictionary)
- Radar.Radar — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.angle (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.cross2D (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.distSqrTo (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.distTo (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.dot (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.flatDistSqrTo (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.flatDistTo (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.getVector (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.isZero (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.list (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.normalise (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.scale (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.set (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.setPitchYaw (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.setVector (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.signedAngle (Runtime class dictionary)
- Radar.Vector3 — DECLARES_METHOD → Radar.Vector3.tuple (Runtime class dictionary)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.isReference (Runtime property descriptor)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.length (Runtime property descriptor)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.lengthSquared (Runtime property descriptor)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.pitch (Runtime property descriptor)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.x (Runtime property descriptor)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.y (Runtime property descriptor)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.yaw (Runtime property descriptor)
- Radar.Vector3 — DECLARES_PROPERTY → Radar.Vector3.z (Runtime property descriptor)
- Radar.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Radar — IMPORTS → BattleReplay (Runtime module namespace reference)
- Radar — IMPORTS → BigWorld (Runtime module namespace reference)
- Radar — IMPORTS → CGF (Runtime module namespace reference)
- Radar — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:32Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 79 relationships.
