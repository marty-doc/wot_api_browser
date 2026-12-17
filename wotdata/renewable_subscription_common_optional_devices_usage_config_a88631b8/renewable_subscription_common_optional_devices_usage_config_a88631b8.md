# renewable_subscription_common.optional_devices_usage_config runtime API

- Module: renewable_subscription_common.optional_devices_usage_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:43Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### renewable_subscription_common.optional_devices_usage_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EQUIPMENT_NAME_TO_GENERIC_OPTIONAL_DEVICE_MAP", 
    "Enum", 
    "GENERIC_OPTIONAL_DEVICE_MAP_TO_EQUIPMENT_NAME", 
    "GenericOptionalDevice", 
    "OptionalDevicesUsageConst", 
    "SoftException", 
    "VehicleLevelClassRoleGroup", 
    "VehicleLoadout", 
    "_getVehicleTypeCompDescr", 
    "_logger", 
    "_parseDevicesLoadouts", 
    "_readOptionalDevicesUsage", 
    "_validateOverrideConfig", 
    "absolute_import", 
    "convertServerDiffToRichTypes", 
    "lmap", 
    "logging", 
    "namedtuple", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIMING_STABILIZER", 
    "ANTIFRAGMENTATION_LINING", 
    "CAMOUFLAGE_NET", 
    "COATED_OPTICS", 
    "COMMANDERS_VIEW", 
    "ENHANCED_AIM_DRIVES", 
    "GROUSERS", 
    "HEALTH_RESERVE", 
    "IMPROVED_CONFIGURATION", 
    "IMPROVED_SIGHTS", 
    "MODERNIZED_AIM_DRIVES_AIMING_STABILIZER", 
    "MODERNIZED_EXTRA_HEALTH_RESERVE_ANTIFRAGMENTATION_LINING", 
    "MODERNIZED_IMPROVED_SIGHTS_ENHANCED_AIM_DRIVES", 
    "MODERNIZED_TURBOCHARGER_ROTATION_MECHANISM", 
    "RADIO_COMMUNICATION", 
    "RAMMER", 
    "ROTATION_MECHANISM", 
    "STEREOSCOPE", 
    "TURBOCHARGER", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.OptionalDevicesUsageConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COPY", 
    "REMOVE", 
    "UPDATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleLevelClassRoleGroup(level, vehClass, role)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "role", 
    "vehClass"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleLevelClassRoleGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleLevelClassRoleGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.vehClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleLoadout(devices, percentage)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "devices", 
    "percentage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleLoadout object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleLoadout object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.devices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout"
}

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.percentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout"
}

### renewable_subscription_common.optional_devices_usage_config._getVehicleTypeCompDescr

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/optional_devices_usage_config.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config._logger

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

### renewable_subscription_common.optional_devices_usage_config._parseDevicesLoadouts

- Kind: function
- Signature: (reader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/optional_devices_usage_config.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config._readOptionalDevicesUsage

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/optional_devices_usage_config.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config._validateOverrideConfig

- Kind: function
- Signature: (configDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "configDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/optional_devices_usage_config.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config.convertServerDiffToRichTypes

- Kind: function
- Signature: (configDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "configDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/optional_devices_usage_config.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.optional_devices_usage_config.lmap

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

### renewable_subscription_common.optional_devices_usage_config.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### renewable_subscription_common.optional_devices_usage_config.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- renewable_subscription_common.optional_devices_usage_config.Enum — DECLARES_METHOD → renewable_subscription_common.optional_devices_usage_config.Enum._convert (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice — INHERITS → enum.Enum (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.OptionalDevicesUsageConst — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup — DECLARES_METHOD → renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._asdict (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup — DECLARES_METHOD → renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._make (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup — DECLARES_METHOD → renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._replace (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.level (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.role (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.vehClass (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout — DECLARES_METHOD → renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._asdict (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout — DECLARES_METHOD → renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._make (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout — DECLARES_METHOD → renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._replace (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout — DECLARES_PROPERTY → renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.devices (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout — DECLARES_PROPERTY → renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.percentage (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout — INHERITS → __builtin__.tuple (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- renewable_subscription_common.optional_devices_usage_config — IMPORTS → items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.optional_devices_usage_config — IMPORTS → logging (Runtime module namespace reference)
- renewable_subscription_common.optional_devices_usage_config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:43Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 22 relationships.
