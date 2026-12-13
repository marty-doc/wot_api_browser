# battleground.mines_object runtime API

- Module: battleground.mines_object
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:02Z
- Symbols: 133
- Resources: 0

## Runtime symbols

### battleground.mines_object

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "CompositeLoaderMixin", 
    "EffectPlayerObject", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "Loader", 
    "Math", 
    "Matrix", 
    "MinesObject", 
    "SequenceIDGenerator", 
    "SequenceObject", 
    "SmartSequenceObject", 
    "SoundGroups", 
    "TerrainAreaObject", 
    "_CONFIG_PATH", 
    "_getEffectResourceMapping", 
    "_getSequenceResourceMapping", 
    "_idGen", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_playerEvents", 
    "loadComponentSystem", 
    "loadMines"
  ]
}

### battleground.mines_object.CompositeLoaderMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CompositeLoaderMixin__invoke", 
    "_piecesNum", 
    "appendPiece", 
    "prepareCompositeLoader"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.mines_object.CompositeLoaderMixin._CompositeLoaderMixin__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

### battleground.mines_object.CompositeLoaderMixin._piecesNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

### battleground.mines_object.CompositeLoaderMixin.appendPiece

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

### battleground.mines_object.CompositeLoaderMixin.prepareCompositeLoader

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

### battleground.mines_object.EffectPlayerObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "effectList", 
    "start", 
    "stop"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

### battleground.mines_object.EffectPlayerObject.start

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.EffectPlayerObject"
}

### battleground.mines_object.EffectPlayerObject.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.EffectPlayerObject"
}

### battleground.mines_object.IBattleDynamicObjectsCache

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

### battleground.mines_object.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

### battleground.mines_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

### battleground.mines_object.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

### battleground.mines_object.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

### battleground.mines_object.IBattleSessionProvider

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

### battleground.mines_object.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

### battleground.mines_object.Loader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.mines_object.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### battleground.mines_object.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

### battleground.mines_object.MinesObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_MinesObject__getSoundObjName", 
    "_MinesObject__getSoundObject", 
    "_MinesObject__isAvatarReady", 
    "_MinesObject__isFirstMine", 
    "_MinesObject__onAvatarReady", 
    "_MinesObject__playActivateMineEffects", 
    "_MinesObject__playDetonateEffects", 
    "_MinesObject__playEffectOnAvatarReady", 
    "_MinesObject__playIdleEffects", 
    "_MinesObject__playStartEffects", 
    "_MinesObject__playStopEffects", 
    "_piecesNum", 
    "activate", 
    "activateMine", 
    "deactivate", 
    "destroy", 
    "detonate", 
    "enableEnemyIdleEffect", 
    "hasActivationEffect", 
    "setActivationTimeDelay", 
    "setIsActivated", 
    "setIsEnemyMarkerEnabled", 
    "setMineNumber", 
    "setPosition"
  ], 
  "bases": [
    "battleground.components.TerrainAreaObject", 
    "battleground.component_loading.CompositeLoaderMixin"
  ]
}

### battleground.mines_object.MinesObject._MinesObject__getSoundObjName

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__getSoundObject

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__isFirstMine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__playActivateMineEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__playDetonateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__playEffectOnAvatarReady

- Kind: method
- Signature: (self, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__playIdleEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__playStartEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._MinesObject__playStopEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject._piecesNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.activateMine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.detonate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.enableEnemyIdleEffect

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.hasActivationEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.setActivationTimeDelay

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.setIsActivated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.setIsEnemyMarkerEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.setMineNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.MinesObject.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.MinesObject"
}

### battleground.mines_object.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.mines_object.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

### battleground.mines_object.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

### battleground.mines_object.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

### battleground.mines_object.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

### battleground.mines_object.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

### battleground.mines_object.SequenceObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "bindAndStart", 
    "enable", 
    "sequence", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

### battleground.mines_object.SequenceObject.bindAndStart

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceObject"
}

### battleground.mines_object.SequenceObject.enable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceObject"
}

### battleground.mines_object.SequenceObject.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceObject"
}

### battleground.mines_object.SequenceObject.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceObject"
}

### battleground.mines_object.SequenceObject.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SequenceObject"
}

### battleground.mines_object.SmartSequenceObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bindAndStart"
  ], 
  "bases": [
    "battleground.components.SequenceObject"
  ]
}

### battleground.mines_object.SmartSequenceObject.bindAndStart

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.SmartSequenceObject"
}

### battleground.mines_object.TerrainAreaObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "assembleOnLoad", 
    "model", 
    "setMotor", 
    "setPosition", 
    "terrainArea"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

### battleground.mines_object.TerrainAreaObject.assembleOnLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.TerrainAreaObject"
}

### battleground.mines_object.TerrainAreaObject.setMotor

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.TerrainAreaObject"
}

### battleground.mines_object.TerrainAreaObject.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.mines_object.TerrainAreaObject"
}

### battleground.mines_object._CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battleground.mines_object._getEffectResourceMapping

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.mines_object._getSequenceResourceMapping

- Kind: function
- Signature: (path, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.mines_object._idGen

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### battleground.mines_object.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### battleground.mines_object.loadComponentSystem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.mines_object.loadMines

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

- battleground.mines_object.CompositeLoaderMixin — DECLARES_METHOD → battleground.mines_object.CompositeLoaderMixin._CompositeLoaderMixin__invoke (Runtime class dictionary)
- battleground.mines_object.CompositeLoaderMixin — DECLARES_METHOD → battleground.mines_object.CompositeLoaderMixin._piecesNum (Runtime class dictionary)
- battleground.mines_object.CompositeLoaderMixin — DECLARES_METHOD → battleground.mines_object.CompositeLoaderMixin.appendPiece (Runtime class dictionary)
- battleground.mines_object.CompositeLoaderMixin — DECLARES_METHOD → battleground.mines_object.CompositeLoaderMixin.prepareCompositeLoader (Runtime class dictionary)
- battleground.mines_object.CompositeLoaderMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.mines_object.EffectPlayerObject — DECLARES_METHOD → battleground.mines_object.EffectPlayerObject.start (Runtime class dictionary)
- battleground.mines_object.EffectPlayerObject — DECLARES_METHOD → battleground.mines_object.EffectPlayerObject.stop (Runtime class dictionary)
- battleground.mines_object.EffectPlayerObject — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.mines_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.mines_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.mines_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.mines_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.mines_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_METHOD → battleground.mines_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.mines_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.mines_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.mines_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.mines_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.mines_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.mines_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.mines_object.Loader — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.applyPoint (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.applyToAxis (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.applyToOrigin (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.applyV4Point (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.applyVector (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.get (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.getElement (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.invert (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.invertOrthonormal (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.lookAt (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.orthogonalProjection (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.perspectiveProjection (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.postMultiply (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.preMultiply (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.set (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setElement (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setIdentity (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setRotateX (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setRotateY (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setRotateYPR (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setRotateZ (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setScale (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setTranslate (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_METHOD → battleground.mines_object.Matrix.setZero (Runtime class dictionary)
- battleground.mines_object.Matrix — DECLARES_PROPERTY → battleground.mines_object.Matrix.determinant (Runtime property descriptor)
- battleground.mines_object.Matrix — DECLARES_PROPERTY → battleground.mines_object.Matrix.isMirrored (Runtime property descriptor)
- battleground.mines_object.Matrix — DECLARES_PROPERTY → battleground.mines_object.Matrix.pitch (Runtime property descriptor)
- battleground.mines_object.Matrix — DECLARES_PROPERTY → battleground.mines_object.Matrix.roll (Runtime property descriptor)
- battleground.mines_object.Matrix — DECLARES_PROPERTY → battleground.mines_object.Matrix.scale (Runtime property descriptor)
- battleground.mines_object.Matrix — DECLARES_PROPERTY → battleground.mines_object.Matrix.translation (Runtime property descriptor)
- battleground.mines_object.Matrix — DECLARES_PROPERTY → battleground.mines_object.Matrix.yaw (Runtime property descriptor)
- battleground.mines_object.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__getSoundObjName (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__getSoundObject (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__isFirstMine (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__onAvatarReady (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__playActivateMineEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__playDetonateEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__playEffectOnAvatarReady (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__playIdleEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__playStartEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._MinesObject__playStopEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject._piecesNum (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.activate (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.activateMine (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.deactivate (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.destroy (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.detonate (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.enableEnemyIdleEffect (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.hasActivationEffect (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.setActivationTimeDelay (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.setIsActivated (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.setIsEnemyMarkerEnabled (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.setMineNumber (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_METHOD → battleground.mines_object.MinesObject.setPosition (Runtime class dictionary)
- battleground.mines_object.MinesObject — DECLARES_PROPERTY → battleground.mines_object.MinesObject._MinesObject__isAvatarReady (Runtime property descriptor)
- battleground.mines_object.MinesObject — INHERITS → battleground.component_loading.CompositeLoaderMixin (Runtime class __bases__)
- battleground.mines_object.MinesObject — INHERITS → battleground.components.TerrainAreaObject (Runtime class __bases__)
- battleground.mines_object.SequenceIDGenerator — DECLARES_METHOD → battleground.mines_object.SequenceIDGenerator.clear (Runtime class dictionary)
- battleground.mines_object.SequenceIDGenerator — DECLARES_METHOD → battleground.mines_object.SequenceIDGenerator.max (Runtime class dictionary)
- battleground.mines_object.SequenceIDGenerator — DECLARES_METHOD → battleground.mines_object.SequenceIDGenerator.next (Runtime class dictionary)
- battleground.mines_object.SequenceIDGenerator — DECLARES_PROPERTY → battleground.mines_object.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- battleground.mines_object.SequenceIDGenerator — DECLARES_PROPERTY → battleground.mines_object.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- battleground.mines_object.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.mines_object.SequenceObject — DECLARES_METHOD → battleground.mines_object.SequenceObject.bindAndStart (Runtime class dictionary)
- battleground.mines_object.SequenceObject — DECLARES_METHOD → battleground.mines_object.SequenceObject.enable (Runtime class dictionary)
- battleground.mines_object.SequenceObject — DECLARES_METHOD → battleground.mines_object.SequenceObject.start (Runtime class dictionary)
- battleground.mines_object.SequenceObject — DECLARES_METHOD → battleground.mines_object.SequenceObject.stop (Runtime class dictionary)
- battleground.mines_object.SequenceObject — DECLARES_METHOD → battleground.mines_object.SequenceObject.unbind (Runtime class dictionary)
- battleground.mines_object.SequenceObject — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.mines_object.SmartSequenceObject — DECLARES_METHOD → battleground.mines_object.SmartSequenceObject.bindAndStart (Runtime class dictionary)
- battleground.mines_object.SmartSequenceObject — INHERITS → battleground.components.SequenceObject (Runtime class __bases__)
- battleground.mines_object.TerrainAreaObject — DECLARES_METHOD → battleground.mines_object.TerrainAreaObject.assembleOnLoad (Runtime class dictionary)
- battleground.mines_object.TerrainAreaObject — DECLARES_METHOD → battleground.mines_object.TerrainAreaObject.setMotor (Runtime class dictionary)
- battleground.mines_object.TerrainAreaObject — DECLARES_METHOD → battleground.mines_object.TerrainAreaObject.setPosition (Runtime class dictionary)
- battleground.mines_object.TerrainAreaObject — INHERITS → battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.mines_object.TerrainAreaObject — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.mines_object — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battleground.mines_object — EXPOSES_RUNTIME_INSTANCE → ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- battleground.mines_object — IMPORTS → AnimationSequence (Runtime module namespace reference)
- battleground.mines_object — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.mines_object — IMPORTS → Math (Runtime module namespace reference)
- battleground.mines_object — IMPORTS → SoundGroups (Runtime module namespace reference)
- battleground.mines_object — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- battleground.mines_object — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:16Z | runtime_introspection | Read-only REPL inventory: 133 symbols and 135 relationships.
