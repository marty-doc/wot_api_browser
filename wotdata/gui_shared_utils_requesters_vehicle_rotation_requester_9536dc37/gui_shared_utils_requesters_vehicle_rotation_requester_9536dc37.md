# gui.shared.utils.requesters.vehicle_rotation_requester runtime API

- Module: gui.shared.utils.requesters.vehicle_rotation_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:49Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.vehicle_rotation_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IVehicleRotationRequester", 
    "VehicleRotationRequester", 
    "absolute_import"
  ]
}

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getBattlesCount", 
    "getGroupNum", 
    "isGroupLocked", 
    "isInfinite"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getBattlesCount

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getGroupNum

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isGroupLocked

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isInfinite

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_groupLocks", 
    "_requestCache", 
    "getBattlesCount", 
    "getGroupNum", 
    "isGroupLocked", 
    "isInfinite", 
    "unlockedBy"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IVehicleRotationRequester"
  ]
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._groupLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getBattlesCount

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getGroupNum

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isGroupLocked

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isInfinite

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.unlockedBy

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getGroupNum (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isGroupLocked (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isInfinite (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getGroupNum (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isGroupLocked (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isInfinite (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.unlockedBy (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._groupLocks (Runtime property descriptor)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester — INHERITS → skeletons.gui.shared.utils.requesters.IVehicleRotationRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:49Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 20 relationships.
