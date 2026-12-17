# account_helpers.optional_devices_assistant_config runtime API

- Module: account_helpers.optional_devices_assistant_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:18Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### account_helpers.optional_devices_assistant_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT_ROLE", 
    "EQUIPMENT_NAME_TO_GENERIC_OPTIONAL_DEVICE_MAP", 
    "ROLE_LABEL_TO_TYPE", 
    "ResMgr", 
    "SoftException", 
    "StringIO", 
    "VEHICLE_CLASS_INDICES", 
    "VehicleLevelClassRoleGroup", 
    "VehicleLoadout", 
    "_FALLBACK_CONFIG_FILE", 
    "_USAGE_CONFIG_FILE", 
    "_USAGE_CONFIG_FILE_LEGENDARY", 
    "_getVehicleTypeCompDescr", 
    "_readOptionalDevicesFallbackUsage", 
    "absolute_import", 
    "csv", 
    "readOptionalDevicesUsageConfig", 
    "readOptionalDevicesUsageFallbackConfig", 
    "typing", 
    "unicode"
  ]
}

### account_helpers.optional_devices_assistant_config.DEFAULT_ROLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.optional_devices_assistant_config.SoftException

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

### account_helpers.optional_devices_assistant_config.StringIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Text I/O implementation using an in-memory buffer.

The initial_value argument sets the value of object.  The newline
argument is like the one of TextIOWrapper's constructor.

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "close", 
    "closed", 
    "getvalue", 
    "line_buffering", 
    "newlines", 
    "next", 
    "read", 
    "readable", 
    "readline", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write"
  ], 
  "bases": [
    "_io._TextIOBase"
  ]
}

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup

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

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup", 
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

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleLevelClassRoleGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup", 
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

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleLevelClassRoleGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup", 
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

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.vehClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

### account_helpers.optional_devices_assistant_config.VehicleLoadout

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

### account_helpers.optional_devices_assistant_config.VehicleLoadout._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout", 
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

### account_helpers.optional_devices_assistant_config.VehicleLoadout._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleLoadout object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout", 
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

### account_helpers.optional_devices_assistant_config.VehicleLoadout._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleLoadout object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout", 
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

### account_helpers.optional_devices_assistant_config.VehicleLoadout.devices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout"
}

### account_helpers.optional_devices_assistant_config.VehicleLoadout.percentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout"
}

### account_helpers.optional_devices_assistant_config._FALLBACK_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.optional_devices_assistant_config._USAGE_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.optional_devices_assistant_config._USAGE_CONFIG_FILE_LEGENDARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.optional_devices_assistant_config._getVehicleTypeCompDescr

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

### account_helpers.optional_devices_assistant_config._readOptionalDevicesFallbackUsage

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
    "filename": "scripts/client/account_helpers/optional_devices_assistant_config.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.optional_devices_assistant_config.readOptionalDevicesUsageConfig

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fileName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/optional_devices_assistant_config.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.optional_devices_assistant_config.readOptionalDevicesUsageFallbackConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/optional_devices_assistant_config.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.optional_devices_assistant_config.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.optional_devices_assistant_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.StringIO — INHERITS → _io._TextIOBase (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup — DECLARES_METHOD → account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._asdict (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup — DECLARES_METHOD → account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._make (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup — DECLARES_METHOD → account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._replace (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.level (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.role (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.vehClass (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.VehicleLoadout — DECLARES_METHOD → account_helpers.optional_devices_assistant_config.VehicleLoadout._asdict (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLoadout — DECLARES_METHOD → account_helpers.optional_devices_assistant_config.VehicleLoadout._make (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLoadout — DECLARES_METHOD → account_helpers.optional_devices_assistant_config.VehicleLoadout._replace (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLoadout — DECLARES_PROPERTY → account_helpers.optional_devices_assistant_config.VehicleLoadout.devices (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLoadout — DECLARES_PROPERTY → account_helpers.optional_devices_assistant_config.VehicleLoadout.percentage (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLoadout — INHERITS → __builtin__.tuple (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config — IMPORTS → ResMgr (Runtime module namespace reference)
- account_helpers.optional_devices_assistant_config — IMPORTS → csv (Runtime module namespace reference)
- account_helpers.optional_devices_assistant_config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:18Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 19 relationships.
