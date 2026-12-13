# helpers_common runtime API

- Module: helpers_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:24Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### helpers_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BattleModifiers", 
    "HALF_PI", 
    "HULL_AIMING_PITCH_BITS", 
    "HitParamsEncoder", 
    "LOG_WARNING", 
    "PI", 
    "SoftException", 
    "TIME_UNITS", 
    "VEHICLE_HIT_EFFECT", 
    "Vector3", 
    "_clipSegmentByAABB", 
    "absolute_import", 
    "bisectLE", 
    "castNumberToPrettyStr", 
    "computeDamageAtDist", 
    "computeMaxDamageDistance", 
    "computeMaxPiercingPowerDistance", 
    "computePiercingPowerAtDist", 
    "computeShotMaxDistance", 
    "decimal_round", 
    "decodeSegment", 
    "division", 
    "encodeSegment", 
    "getComponentIndexFromEncodedSegment", 
    "getEncodedSegmentContextData", 
    "getFinalRetrainCost", 
    "getPercentFromFloat", 
    "getRetrainCost", 
    "interpolateLinearly", 
    "isAllRetrainOperationFree", 
    "math", 
    "packChunkObstacles", 
    "packFloat", 
    "packHullAimingPitch", 
    "parseDuration", 
    "reprSlots", 
    "round_py2_style_int", 
    "setDamageSticker", 
    "setEncodedSegmentContextData", 
    "typing", 
    "unpackChunkObstacles", 
    "unpackHullAimingPitch", 
    "unpacklFloat", 
    "vehicles"
  ]
}

### helpers_common.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### helpers_common.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.BattleModifiers"
}

### helpers_common.HALF_PI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers_common.HULL_AIMING_PITCH_BITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers_common.HitParamsEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "INVALID_HIT_PARAMS", 
    "decode", 
    "encode", 
    "getHitType", 
    "getPrefabEffIndex", 
    "setHitType", 
    "setPrefabEffIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers_common.HitParamsEncoder.decode

- Kind: method
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.HitParamsEncoder"
}

### helpers_common.HitParamsEncoder.encode

- Kind: method
- Signature: (cls, hitType, shellType, caliber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.HitParamsEncoder"
}

### helpers_common.HitParamsEncoder.getHitType

- Kind: method
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.HitParamsEncoder"
}

### helpers_common.HitParamsEncoder.getPrefabEffIndex

- Kind: method
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.HitParamsEncoder"
}

### helpers_common.HitParamsEncoder.setHitType

- Kind: method
- Signature: (params, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.HitParamsEncoder"
}

### helpers_common.HitParamsEncoder.setPrefabEffIndex

- Kind: method
- Signature: (params, prefabEffIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.HitParamsEncoder"
}

### helpers_common.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.PI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers_common.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### helpers_common.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### helpers_common.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers_common.VEHICLE_HIT_EFFECT"
}

### helpers_common.Vector3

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

### helpers_common.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers_common.Vector3"
}

### helpers_common._clipSegmentByAABB

- Kind: function
- Signature: (start, stop, aabb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.bisectLE

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.castNumberToPrettyStr

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.computeDamageAtDist

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.computeMaxDamageDistance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.computeMaxPiercingPowerDistance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.computePiercingPowerAtDist

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.computeShotMaxDistance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.decodeSegment

- Kind: function
- Signature: (segment, bbox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.encodeSegment

- Kind: function
- Signature: (bbox, componentIndex, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.getComponentIndexFromEncodedSegment

- Kind: function
- Signature: (segment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.getEncodedSegmentContextData

- Kind: function
- Signature: (segment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.getFinalRetrainCost

- Kind: function
- Signature: (tmanDescr, cost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.getPercentFromFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.getRetrainCost

- Kind: function
- Signature: (tankmanCost, opts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.interpolateLinearly

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.isAllRetrainOperationFree

- Kind: function
- Signature: (tmanDescr, retrainCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.packChunkObstacles

- Kind: function
- Signature: (obstacles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.packFloat

- Kind: function
- Signature: (value, minBound, maxBound, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.packHullAimingPitch

- Kind: function
- Signature: (angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.parseDuration

- Kind: function
- Signature: (timeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.reprSlots

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.setDamageSticker

- Kind: function
- Signature: (sticker, effectsIndex, prefabEffIndex, isPierced)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.setEncodedSegmentContextData

- Kind: function
- Signature: (segment, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.unpackChunkObstacles

- Kind: function
- Signature: (obstacles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.unpackHullAimingPitch

- Kind: function
- Signature: (packedAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers_common.unpacklFloat

- Kind: function
- Signature: (packedValue, minBound, maxBound, bits)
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

- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers._initFromConfig (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers._initFromDescr (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.descr (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.domain (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.get (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.getConstantsModification (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.getVehicleModification (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.haveDomain (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.haveScope (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.id (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.retrieveDescr (Runtime class dictionary)
- helpers_common.BattleModifiers — DECLARES_METHOD → helpers_common.BattleModifiers.scope (Runtime class dictionary)
- helpers_common.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- helpers_common.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- helpers_common.HitParamsEncoder — DECLARES_METHOD → helpers_common.HitParamsEncoder.decode (Runtime class dictionary)
- helpers_common.HitParamsEncoder — DECLARES_METHOD → helpers_common.HitParamsEncoder.encode (Runtime class dictionary)
- helpers_common.HitParamsEncoder — DECLARES_METHOD → helpers_common.HitParamsEncoder.getHitType (Runtime class dictionary)
- helpers_common.HitParamsEncoder — DECLARES_METHOD → helpers_common.HitParamsEncoder.getPrefabEffIndex (Runtime class dictionary)
- helpers_common.HitParamsEncoder — DECLARES_METHOD → helpers_common.HitParamsEncoder.setHitType (Runtime class dictionary)
- helpers_common.HitParamsEncoder — DECLARES_METHOD → helpers_common.HitParamsEncoder.setPrefabEffIndex (Runtime class dictionary)
- helpers_common.HitParamsEncoder — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers_common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers_common.VEHICLE_HIT_EFFECT — DECLARES_METHOD → helpers_common.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.angle (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.cross2D (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.distSqrTo (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.distTo (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.dot (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.flatDistSqrTo (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.flatDistTo (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.getVector (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.isZero (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.list (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.normalise (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.scale (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.set (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.setPitchYaw (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.setVector (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.signedAngle (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_METHOD → helpers_common.Vector3.tuple (Runtime class dictionary)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.isReference (Runtime property descriptor)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.length (Runtime property descriptor)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.lengthSquared (Runtime property descriptor)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.pitch (Runtime property descriptor)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.x (Runtime property descriptor)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.y (Runtime property descriptor)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.yaw (Runtime property descriptor)
- helpers_common.Vector3 — DECLARES_PROPERTY → helpers_common.Vector3.z (Runtime property descriptor)
- helpers_common.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- helpers_common — IMPORTS → items.vehicles (Runtime module namespace reference)
- helpers_common — IMPORTS → math (Runtime module namespace reference)
- helpers_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:24Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 57 relationships.
