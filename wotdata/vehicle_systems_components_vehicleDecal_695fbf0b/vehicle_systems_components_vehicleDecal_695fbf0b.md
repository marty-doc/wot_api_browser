# vehicle_systems.components.vehicleDecal runtime API

- Module: vehicle_systems.components.vehicleDecal
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:22Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicleDecal

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BigWorld", 
    "ISettingsCore", 
    "TankPartNames", 
    "VehicleDecal", 
    "absolute_import", 
    "dependency", 
    "weakref"
  ]
}

### vehicle_systems.components.vehicleDecal.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore"
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore"
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore"
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore"
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore"
}

### vehicle_systems.components.vehicleDecal.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicleDecal.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DECALS_OFF", 
    "OCCLUSION_DECAL", 
    "_VehicleDecal__attach", 
    "_VehicleDecal__createDecal", 
    "_VehicleDecal__createDecals", 
    "_VehicleDecal__reattach", 
    "attach", 
    "create", 
    "destroy", 
    "detach", 
    "getDecalType", 
    "onSettingsChanged", 
    "settingsCore"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__createDecal

- Kind: method
- Signature: (self, transform, applyToAll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transform", 
      "applyToAll"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__createDecals

- Kind: method
- Signature: (self, decalType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decalType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__reattach

- Kind: method
- Signature: (self, decalType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decalType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal.getDecalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicleDecal.VehicleDecal.onSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicleDecal.VehicleDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 102, 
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

- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.applySetting (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.applySettings (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.applyStorages (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.clear (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.clearStorages (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.confirmChanges (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.fini (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.getApplyMethod (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.getSetting (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.init (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.isSettingChanged (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.packSettings (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.previewSetting (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.revertSettings (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_PROPERTY → vehicle_systems.components.vehicleDecal.ISettingsCore.interfaceScale (Runtime property descriptor)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_PROPERTY → vehicle_systems.components.vehicleDecal.ISettingsCore.isReady (Runtime property descriptor)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_PROPERTY → vehicle_systems.components.vehicleDecal.ISettingsCore.options (Runtime property descriptor)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_PROPERTY → vehicle_systems.components.vehicleDecal.ISettingsCore.serverSettings (Runtime property descriptor)
- vehicle_systems.components.vehicleDecal.ISettingsCore — DECLARES_PROPERTY → vehicle_systems.components.vehicleDecal.ISettingsCore.storages (Runtime property descriptor)
- vehicle_systems.components.vehicleDecal.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicleDecal.TankPartNames — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.TankPartNames — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__attach (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__createDecal (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__createDecals (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal._VehicleDecal__reattach (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal.attach (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal.create (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal.destroy (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal.detach (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal.getDecalType (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — DECLARES_METHOD → vehicle_systems.components.vehicleDecal.VehicleDecal.onSettingsChanged (Runtime class dictionary)
- vehicle_systems.components.vehicleDecal.VehicleDecal — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicleDecal — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.vehicleDecal — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.vehicleDecal — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:22Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 39 relationships.
