# death_zones_helpers runtime API

- Module: death_zones_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:09Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### death_zones_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ArenaType", 
    "DEATH_ZONES_STRATEGY", 
    "DEATH_ZONE_IDS", 
    "Vector2", 
    "ZONES_SIZE", 
    "ZONE_STATE", 
    "_getZoneBoundsFromId", 
    "_getZoneIdFromPosition", 
    "absolute_import", 
    "division", 
    "getZoneCenterFromId", 
    "getZoneCenterFromIdFor", 
    "getZoneIdFromPosition", 
    "getZoneIdFromPositionFor", 
    "idxFrom", 
    "lrange", 
    "scale10To", 
    "zoneIdFrom"
  ]
}

### death_zones_helpers.DEATH_ZONES_STRATEGY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CENTER_DISTANT_FIRST", 
    "LEFT_RIGHT_RANDOM_CHOICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### death_zones_helpers.Vector2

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

### death_zones_helpers.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "death_zones_helpers.Vector2"
}

### death_zones_helpers.ZONES_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### death_zones_helpers.ZONE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### death_zones_helpers._getZoneBoundsFromId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers._getZoneIdFromPosition

- Kind: function
- Signature: (lowerLeft, upperRight, position, zoneSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.getZoneCenterFromId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.getZoneCenterFromIdFor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.getZoneIdFromPosition

- Kind: function
- Signature: (arenaTypeID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.getZoneIdFromPositionFor

- Kind: function
- Signature: (zoneSize, boundbox, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.idxFrom

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.scale10To

- Kind: function
- Signature: (zoneSize, zoneId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### death_zones_helpers.zoneIdFrom

- Kind: function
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

- death_zones_helpers.DEATH_ZONES_STRATEGY — INHERITS → __builtin__.object (Runtime class __bases__)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.angle (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.cross2D (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.distSqrTo (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.distTo (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.dot (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.flatDistSqrTo (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.flatDistTo (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.getVector (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.list (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.normalise (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.scale (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.set (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.setPitchYaw (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.setVector (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.signedAngle (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_METHOD → death_zones_helpers.Vector2.tuple (Runtime class dictionary)
- death_zones_helpers.Vector2 — DECLARES_PROPERTY → death_zones_helpers.Vector2.isReference (Runtime property descriptor)
- death_zones_helpers.Vector2 — DECLARES_PROPERTY → death_zones_helpers.Vector2.length (Runtime property descriptor)
- death_zones_helpers.Vector2 — DECLARES_PROPERTY → death_zones_helpers.Vector2.lengthSquared (Runtime property descriptor)
- death_zones_helpers.Vector2 — DECLARES_PROPERTY → death_zones_helpers.Vector2.x (Runtime property descriptor)
- death_zones_helpers.Vector2 — DECLARES_PROPERTY → death_zones_helpers.Vector2.y (Runtime property descriptor)
- death_zones_helpers.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- death_zones_helpers.ZONE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- death_zones_helpers — IMPORTS → ArenaType (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:09Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 25 relationships.
