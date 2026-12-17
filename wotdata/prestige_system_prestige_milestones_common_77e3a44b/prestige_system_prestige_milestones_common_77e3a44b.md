# prestige_system.prestige_milestones_common runtime API

- Module: prestige_system.prestige_milestones_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:29Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### prestige_system.prestige_milestones_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "Any", 
    "Dict", 
    "ErrorStrType", 
    "IS_CLIENT", 
    "InvoiceStatusType", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "MilestoneData", 
    "MilestonesCacheType", 
    "MilestonesType", 
    "Optional", 
    "OverrideItem", 
    "PrestigeLevelType", 
    "PrestigeMilestonesConfig", 
    "Set", 
    "Union", 
    "VehCDType", 
    "_g_cache", 
    "absolute_import", 
    "applyOverrideMilestones", 
    "buildDossiers2Cache", 
    "computeMilestonesCache", 
    "computePrestigeMilestonesCache", 
    "copy", 
    "getCache", 
    "getDossiers2Cache"
  ]
}

### prestige_system.prestige_milestones_common.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### prestige_system.prestige_milestones_common.ErrorStrType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 40, 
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
    "isdigit", 
    "islower", 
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

### prestige_system.prestige_milestones_common.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### prestige_system.prestige_milestones_common.InvoiceStatusType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prestige_system.prestige_milestones_common.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### prestige_system.prestige_milestones_common.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### prestige_system.prestige_milestones_common.MilestoneData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### prestige_system.prestige_milestones_common.MilestonesCacheType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### prestige_system.prestige_milestones_common.MilestonesType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### prestige_system.prestige_milestones_common.OverrideItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### prestige_system.prestige_milestones_common.PrestigeLevelType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prestige_system.prestige_milestones_common.PrestigeMilestonesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "milestones"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prestige_system.prestige_milestones_common.PrestigeMilestonesConfig.milestones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_milestones_common.PrestigeMilestonesConfig"
}

### prestige_system.prestige_milestones_common.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### prestige_system.prestige_milestones_common.VehCDType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prestige_system.prestige_milestones_common.applyOverrideMilestones

- Kind: function
- Signature: (vehicleMilestones, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleMilestones", 
      "override"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/prestige_system/prestige_milestones_common.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_milestones_common.buildDossiers2Cache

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
    "filename": "scripts/common/dossiers2/custom/cache.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_milestones_common.computeMilestonesCache

- Kind: function
- Signature: (defaultMilestones, overrideItems, enabledVehicleLevels, vehiclesByLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "defaultMilestones", 
      "overrideItems", 
      "enabledVehicleLevels", 
      "vehiclesByLevel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/prestige_system/prestige_milestones_common.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_milestones_common.computePrestigeMilestonesCache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "config", 
      "cache", 
      "dossiers2Cache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/prestige_system/prestige_milestones_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_milestones_common.copy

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

### prestige_system.prestige_milestones_common.getCache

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
    "filename": "scripts/common/prestige_system/prestige_milestones_common.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_milestones_common.getDossiers2Cache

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
    "filename": "scripts/common/dossiers2/custom/cache.py", 
    "first_line": 53, 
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

- prestige_system.prestige_milestones_common.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- prestige_system.prestige_milestones_common.ErrorStrType — INHERITS → __builtin__.basestring (Runtime class __bases__)
- prestige_system.prestige_milestones_common.InvoiceStatusType — INHERITS → __builtin__.object (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestoneData — INHERITS → __builtin__.dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestoneData — INHERITS → typing.Dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestoneData — INHERITS → typing.MutableMapping (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestonesCacheType — INHERITS → __builtin__.dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestonesCacheType — INHERITS → typing.Dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestonesCacheType — INHERITS → typing.MutableMapping (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestonesType — INHERITS → __builtin__.dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestonesType — INHERITS → typing.Dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.MilestonesType — INHERITS → typing.MutableMapping (Runtime class __bases__)
- prestige_system.prestige_milestones_common.OverrideItem — INHERITS → __builtin__.dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.OverrideItem — INHERITS → typing.Dict (Runtime class __bases__)
- prestige_system.prestige_milestones_common.OverrideItem — INHERITS → typing.MutableMapping (Runtime class __bases__)
- prestige_system.prestige_milestones_common.PrestigeLevelType — INHERITS → __builtin__.object (Runtime class __bases__)
- prestige_system.prestige_milestones_common.PrestigeMilestonesConfig — DECLARES_PROPERTY → prestige_system.prestige_milestones_common.PrestigeMilestonesConfig.milestones (Runtime property descriptor)
- prestige_system.prestige_milestones_common.PrestigeMilestonesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- prestige_system.prestige_milestones_common.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- prestige_system.prestige_milestones_common.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- prestige_system.prestige_milestones_common.VehCDType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:29Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
