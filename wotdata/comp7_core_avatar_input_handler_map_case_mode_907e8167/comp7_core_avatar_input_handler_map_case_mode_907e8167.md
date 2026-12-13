# comp7_core.avatar_input_handler.map_case_mode runtime API

- Module: comp7_core.avatar_input_handler.map_case_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:20Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### comp7_core.avatar_input_handler.map_case_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "Comp7ArenaBoundArtilleryStrikeSelector", 
    "Comp7ArenaBoundPlaneStrikeSelector", 
    "Comp7PoiArtilleryStrikeSelector", 
    "Comp7PoiIlluminationFlareStrikeSelector", 
    "IBattleSessionProvider", 
    "Vector2", 
    "_ArenaBoundArtilleryStrikeSelector", 
    "_DEFAULT_STRIKE_DIRECTION", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7ArenaBoundArtilleryStrikeSelector__onRoleEquipmentStateChanged", 
    "_Comp7ArenaBoundArtilleryStrikeSelector__sessionProvider", 
    "_getAreaSize", 
    "_getRadius", 
    "destroy"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
  ]
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._Comp7ArenaBoundArtilleryStrikeSelector__onRoleEquipmentStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getAreaSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundPlaneStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
  ]
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAreaSize", 
    "_getRadius"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
  ]
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getAreaSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAreaSize", 
    "_getRadius"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
  ]
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getAreaSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider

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

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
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
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenaBoundArtilleryStrikeSelector__intersected", 
    "_getRadius", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

### comp7_core.avatar_input_handler.map_case_mode._logger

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

- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._Comp7ArenaBoundArtilleryStrikeSelector__onRoleEquipmentStateChanged (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getAreaSize (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector.destroy (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundPlaneStrikeSelector — INHERITS → comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getAreaSize (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getAreaSize (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.angle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.cross2D (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.distSqrTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.distTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.dot (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistSqrTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.getVector (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.list (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.normalise (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.scale (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.set (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.setPitchYaw (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.setVector (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.signedAngle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode.Vector2.tuple (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.Vector2.isReference (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.Vector2.length (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.Vector2.lengthSquared (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.Vector2.x (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — DECLARES_PROPERTY → comp7_core.avatar_input_handler.map_case_mode.Vector2.y (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.destroy (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.tick (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.avatar_input_handler.map_case_mode — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.avatar_input_handler.map_case_mode — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_core.avatar_input_handler.map_case_mode — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:20Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 80 relationships.
