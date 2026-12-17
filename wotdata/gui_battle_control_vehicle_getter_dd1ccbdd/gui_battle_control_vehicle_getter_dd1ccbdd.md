# gui.battle_control.vehicle_getter runtime API

- Module: gui.battle_control.vehicle_getter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:52Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.battle_control.vehicle_getter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AUTO_ROTATION_FLAG", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "TRACK_WITHIN_TRACK_DEVICES", 
    "TankmenStatesIterator", 
    "VEHICLE_DEVICES", 
    "VEHICLE_INDICATOR_TYPE", 
    "VehicleDeviceStatesIterator", 
    "WHEELED_VEHICLE_DEVICES", 
    "_COATED_OPTICS_TAG", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "getAutoRotationFlag", 
    "getCrewMainRolesWithIndexes", 
    "getCrewMainRolesWoIndexes", 
    "getOptionalDevices", 
    "getOptionalDevicesByVehID", 
    "getVehicleIndicatorType", 
    "getYawLimits", 
    "hasTurretRotator", 
    "hasYawLimits", 
    "isCoatedOpticsInstalled", 
    "isTrackWithinTrackTech", 
    "isWheeledTech", 
    "lmap"
  ]
}

### gui.battle_control.vehicle_getter.AUTO_ROTATION_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IGNORE_IN_UI", 
    "TURN_OFF", 
    "TURN_ON"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.battle_control.vehicle_getter.TankmenStatesIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.vehicle_getter.TankmenStatesIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.vehicle_getter.TankmenStatesIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.VEHICLE_INDICATOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AT_SPG", 
    "DEFAULT", 
    "SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter._COATED_OPTICS_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.vehicle_getter.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_control.vehicle_getter.getAutoRotationFlag

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.getCrewMainRolesWithIndexes

- Kind: function
- Signature: (crewRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewRoles"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.getCrewMainRolesWoIndexes

- Kind: function
- Signature: (crewRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewRoles"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.getOptionalDevices

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.getOptionalDevicesByVehID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleID", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.getVehicleIndicatorType

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.getYawLimits

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.hasTurretRotator

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.hasYawLimits

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.isCoatedOpticsInstalled

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.isTrackWithinTrackTech

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.isWheeledTech

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/vehicle_getter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.vehicle_getter.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.vehicle_getter.AUTO_ROTATION_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.battle_control.vehicle_getter.TankmenStatesIterator — DECLARES_METHOD → gui.battle_control.vehicle_getter.TankmenStatesIterator.next (Runtime class dictionary)
- gui.battle_control.vehicle_getter.TankmenStatesIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.vehicle_getter.VEHICLE_INDICATOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator — DECLARES_METHOD → gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.clear (Runtime class dictionary)
- gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator — DECLARES_METHOD → gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.next (Runtime class dictionary)
- gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.vehicle_getter.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.vehicle_getter — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:52Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 9 relationships.
