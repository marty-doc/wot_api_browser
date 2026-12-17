# gui.Scaleform.daapi.view.battle.shared.markers2d.settings runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.markers2d.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:08Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CommonMarkerType", 
    "DamageType", 
    "EVENT_BUS_SCOPE", 
    "IntEnum", 
    "MARKERS_COLOR_SCHEME_PREFIX", 
    "MARKER_POSITION_ADJUSTMENT", 
    "MARKER_SYMBOL_NAME", 
    "SCOPE", 
    "Vector3", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.DamageType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FROM_OTHER", 
    "FROM_PLAYER", 
    "FROM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.MARKERS_COLOR_SCHEME_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.MARKER_SYMBOL_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTENTION_MARKER", 
    "EQUIPMENT_MARKER", 
    "FLAG_MARKER", 
    "HEADQUARTER_TYPE", 
    "LOCATION_MARKER", 
    "NAVIGATION_MARKER", 
    "SAFE_ZONE_MARKER", 
    "SECTOR_BASE_TYPE", 
    "SECTOR_WARNING_MARKER", 
    "SHOOTING_MARKER", 
    "STATIC_ARTY_MARKER", 
    "STATIC_OBJECT_MARKER", 
    "STEP_REPAIR_MARKER_TYPE", 
    "TARGET_MARKER", 
    "TARGET_POINT_MARKER", 
    "UNSPOTTED_MARKER_HIT", 
    "VEHICLE_MARKER", 
    "WAYPOINT_MARKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.SCOPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.DamageType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.MARKER_SYMBOL_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.angle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.cross2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.dot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.getVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isFinite (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.list (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.normalise (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.scale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setPitchYaw (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.signedAngle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.tuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isReference (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.length (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.lengthSquared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.x (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.y (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.z (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:08Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 33 relationships.
