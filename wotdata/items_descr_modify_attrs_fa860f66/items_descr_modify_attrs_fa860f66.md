# items.descr_modify_attrs runtime API

- Module: items.descr_modify_attrs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:20Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### items.descr_modify_attrs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "APPLIERS", 
    "AttrDict", 
    "DESCR_MODIFY_ATTRS_ALLOWED", 
    "DESCR_MODIFY_ATTRS_TYPE", 
    "DESCR_MODIFY_ATTR_PREFIX", 
    "EngineWrapper", 
    "GunWrapper", 
    "HP_TO_WATTS", 
    "IS_ARRAY", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "ItemWrapper", 
    "KMH_TO_MS", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "MERGERS", 
    "MODIFIER_TYPE", 
    "MS_TO_KMH", 
    "TYPE_CHECKING", 
    "TurretWrapper", 
    "VehDescrWrapper", 
    "XPhysics", 
    "absolute_import", 
    "applyDescrModifyAttrs", 
    "applyMergedDescrModifyAttrs", 
    "armorSpallProcessor", 
    "arrayItemApplyerDegrees", 
    "atan", 
    "cached_property", 
    "cached_property_namedtuple", 
    "chassisRotationSpeedDegrees", 
    "checkAttrName", 
    "copy", 
    "customValueProcessors", 
    "degrees", 
    "division", 
    "enginePowerProcessor", 
    "getAttrValue", 
    "gunPitchLimitsNameMap", 
    "gunPitchLimitsProcessor", 
    "gunTurretYawLimitsDegrees", 
    "inspect", 
    "iteritems", 
    "lrange", 
    "maxSpeedBackProcesser", 
    "maxSpeedForwardProcesser", 
    "mergeDescrModifyAttrs", 
    "opOrder", 
    "parseValue", 
    "partial", 
    "processValue", 
    "proxy", 
    "radians", 
    "shotSpeedProcessor", 
    "tan", 
    "xrange"
  ]
}

### items.descr_modify_attrs.AttrDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.descr_modify_attrs.DESCR_MODIFY_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.descr_modify_attrs.EngineWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setSpeedLimits"
  ], 
  "bases": [
    "items.descr_modify_attrs.ItemWrapper"
  ]
}

### items.descr_modify_attrs.EngineWrapper.setSpeedLimits

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.descr_modify_attrs.EngineWrapper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.GunWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "shotDispersionRadius"
  ], 
  "bases": [
    "items.descr_modify_attrs.ItemWrapper"
  ]
}

### items.descr_modify_attrs.GunWrapper.shotDispersionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.descr_modify_attrs.GunWrapper"
}

### items.descr_modify_attrs.HP_TO_WATTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.descr_modify_attrs.IS_ARRAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.descr_modify_attrs.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.descr_modify_attrs.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.descr_modify_attrs.ItemWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setters", 
    "isSetter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.ItemWrapper.isSetter

- Kind: method
- Signature: (self, attrName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.descr_modify_attrs.ItemWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.KMH_TO_MS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.descr_modify_attrs.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.descr_modify_attrs.MODIFIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADD", 
    "MUL", 
    "SET"
  ], 
  "bases": []
}

### items.descr_modify_attrs.MS_TO_KMH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.descr_modify_attrs.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.descr_modify_attrs.TurretWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "rotationSpeedDegrees"
  ], 
  "bases": [
    "items.descr_modify_attrs.ItemWrapper"
  ]
}

### items.descr_modify_attrs.TurretWrapper.rotationSpeedDegrees

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.descr_modify_attrs.TurretWrapper"
}

### items.descr_modify_attrs.VehDescrWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_VehDescrWrapper__appendActiveGunFinalizer", 
    "_VehDescrWrapper__hasArmorSpalls", 
    "_VehDescrWrapper__projectileSpeedFactor", 
    "_VehDescrWrapper__xphysics", 
    "ammoBayHealth", 
    "autoShoot", 
    "chassis", 
    "chassisShotDispersionFactors", 
    "dualAccuracy", 
    "dualGun", 
    "engine", 
    "finalize", 
    "fuelTank", 
    "gun", 
    "gunPitchLimits", 
    "gunShotDispersionFactors", 
    "gunShotsLen", 
    "hull", 
    "hullAimingParamsPitch", 
    "projectileSpeedFactor", 
    "radio", 
    "secondaryGun0", 
    "secondaryGunShell0", 
    "secondaryGunShellType0", 
    "secondaryGunShellTypeArmorSpalls0", 
    "secondaryGunShot0", 
    "secondaryGunShots", 
    "secondaryGuns", 
    "shell0", 
    "shell1", 
    "shell2", 
    "shellType0", 
    "shellType1", 
    "shellType2", 
    "shellTypeArmorSpalls0", 
    "shellTypeArmorSpalls1", 
    "shellTypeArmorSpalls2", 
    "shot0", 
    "shot1", 
    "shot2", 
    "shots", 
    "siegeModeParams", 
    "turret", 
    "twinGun", 
    "type", 
    "typeCollisionEffectVelocities", 
    "typeDamageByStaticsChances", 
    "typeInvisibilityDeltas", 
    "xphysicsChassis", 
    "xphysicsEngine"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__appendActiveGunFinalizer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__hasArmorSpalls

- Kind: method
- Signature: (self, ind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.VehDescrWrapper.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.VehDescrWrapper.projectileSpeedFactor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.XPhysics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_XPhysics__item", 
    "_XPhysics__xphysics", 
    "chassis", 
    "engine"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.XPhysics._XPhysics__item

- Kind: method
- Signature: (self, itemName, itemSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.descr_modify_attrs.XPhysics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemName", 
      "itemSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.XPhysics.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.descr_modify_attrs.XPhysics"
}

### items.descr_modify_attrs.XPhysics.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.descr_modify_attrs.XPhysics"
}

### items.descr_modify_attrs.applyDescrModifyAttrs

- Kind: function
- Signature: (vehDescr, modifiersList, filter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "modifiersList", 
      "filter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.applyMergedDescrModifyAttrs

- Kind: function
- Signature: (vehDescr, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehDescr", 
      "attrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.armorSpallProcessor

- Kind: function
- Signature: (spallValueName, obj, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "spallValueName", 
      "obj", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.arrayItemApplyerDegrees

- Kind: function
- Signature: (arr, index, value, applier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "arr", 
      "index", 
      "value", 
      "applier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.atan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atan(x)

Return the arc tangent (measured in radians) of x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "atan(x)\n\nReturn the arc tangent (measured in radians) of x.", 
    "kind": "native_callable"
  }
}

### items.descr_modify_attrs.cached_property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.cached_property_namedtuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.chassisRotationSpeedDegrees

- Kind: function
- Signature: (chassis, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "chassis", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.checkAttrName

- Kind: function
- Signature: (attrName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.degrees

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

degrees(x)

Convert angle x from radians to degrees.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "degrees(x)\n\nConvert angle x from radians to degrees.", 
    "kind": "native_callable"
  }
}

### items.descr_modify_attrs.enginePowerProcessor

- Kind: function
- Signature: (engine, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "engine", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.getAttrValue

- Kind: function
- Signature: (vehDescr, attrName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehDescr", 
      "attrName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.gunPitchLimitsProcessor

- Kind: function
- Signature: (obj, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "obj", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.gunTurretYawLimitsDegrees

- Kind: function
- Signature: (obj, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "obj", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.descr_modify_attrs.lrange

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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### items.descr_modify_attrs.maxSpeedBackProcesser

- Kind: function
- Signature: (engine, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "engine", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.maxSpeedForwardProcesser

- Kind: function
- Signature: (engine, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "engine", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.mergeDescrModifyAttrs

- Kind: function
- Signature: (modifiersList, filter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modifiersList", 
      "filter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.parseValue

- Kind: function
- Signature: (attrName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.processValue

- Kind: function
- Signature: (obj, valueName, index, operation, attrName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "obj", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.proxy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "proxy(object[, callback]) -- create a proxy object that weakly\nreferences 'object'.  'callback', if given, is called with a\nreference to the proxy when 'object' is about to be finalized.", 
    "kind": "native_callable"
  }
}

### items.descr_modify_attrs.radians

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

radians(x)

Convert angle x from degrees to radians.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "radians(x)\n\nConvert angle x from degrees to radians.", 
    "kind": "native_callable"
  }
}

### items.descr_modify_attrs.shotSpeedProcessor

- Kind: function
- Signature: (obj, valueName, index, operation, attrName, value, vehDescrWrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "obj", 
      "valueName", 
      "index", 
      "operation", 
      "attrName", 
      "value", 
      "vehDescrWrapper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/descr_modify_attrs.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.descr_modify_attrs.tan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tan(x)

Return the tangent of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "tan(x)\n\nReturn the tangent of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### items.descr_modify_attrs.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.descr_modify_attrs.AttrDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.descr_modify_attrs.EngineWrapper — DECLARES_METHOD → items.descr_modify_attrs.EngineWrapper.setSpeedLimits (Runtime class dictionary)
- items.descr_modify_attrs.EngineWrapper — INHERITS → items.descr_modify_attrs.ItemWrapper (Runtime class __bases__)
- items.descr_modify_attrs.GunWrapper — DECLARES_PROPERTY → items.descr_modify_attrs.GunWrapper.shotDispersionRadius (Runtime property descriptor)
- items.descr_modify_attrs.GunWrapper — INHERITS → items.descr_modify_attrs.ItemWrapper (Runtime class __bases__)
- items.descr_modify_attrs.ItemWrapper — DECLARES_METHOD → items.descr_modify_attrs.ItemWrapper.isSetter (Runtime class dictionary)
- items.descr_modify_attrs.ItemWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.TurretWrapper — DECLARES_PROPERTY → items.descr_modify_attrs.TurretWrapper.rotationSpeedDegrees (Runtime property descriptor)
- items.descr_modify_attrs.TurretWrapper — INHERITS → items.descr_modify_attrs.ItemWrapper (Runtime class __bases__)
- items.descr_modify_attrs.VehDescrWrapper — DECLARES_METHOD → items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__appendActiveGunFinalizer (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper — DECLARES_METHOD → items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__hasArmorSpalls (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper — DECLARES_METHOD → items.descr_modify_attrs.VehDescrWrapper.finalize (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper — DECLARES_METHOD → items.descr_modify_attrs.VehDescrWrapper.projectileSpeedFactor (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.XPhysics — DECLARES_METHOD → items.descr_modify_attrs.XPhysics._XPhysics__item (Runtime class dictionary)
- items.descr_modify_attrs.XPhysics — DECLARES_PROPERTY → items.descr_modify_attrs.XPhysics.chassis (Runtime property descriptor)
- items.descr_modify_attrs.XPhysics — DECLARES_PROPERTY → items.descr_modify_attrs.XPhysics.engine (Runtime property descriptor)
- items.descr_modify_attrs.XPhysics — INHERITS → __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.cached_property_namedtuple — INHERITS → __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:20Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 23 relationships.
