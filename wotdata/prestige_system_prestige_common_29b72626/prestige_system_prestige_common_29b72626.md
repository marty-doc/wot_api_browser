# prestige_system.prestige_common runtime API

- Module: prestige_system.prestige_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:29Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### prestige_system.prestige_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IS_CLIENT", 
    "PrestigeConfig", 
    "PrestigeGrade", 
    "absolute_import", 
    "computePrestigeCache", 
    "getCache", 
    "typing"
  ]
}

### prestige_system.prestige_common.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### prestige_system.prestige_common.PrestigeConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GradeKeys", 
    "defaultMaxLevel", 
    "getSortedGrades", 
    "getSortedMainGrades", 
    "getVehiclePoints", 
    "grades", 
    "isEnabled", 
    "prestigeCoefficient", 
    "prestigePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prestige_system.prestige_common.PrestigeConfig.defaultMaxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

### prestige_system.prestige_common.PrestigeConfig.getSortedGrades

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prestige_system.prestige_common.PrestigeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "level"
    ], 
    "filename": "scripts/common/prestige_system/prestige_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_common.PrestigeConfig.getSortedMainGrades

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prestige_system.prestige_common.PrestigeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "level"
    ], 
    "filename": "scripts/common/prestige_system/prestige_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_common.PrestigeConfig.getVehiclePoints

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prestige_system.prestige_common.PrestigeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/prestige_system/prestige_common.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_common.PrestigeConfig.grades

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

### prestige_system.prestige_common.PrestigeConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

### prestige_system.prestige_common.PrestigeConfig.prestigeCoefficient

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

### prestige_system.prestige_common.PrestigeConfig.prestigePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

### prestige_system.prestige_common.PrestigeGrade

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PrestigeGrade(level, prestigeMarkID, main)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "main", 
    "prestigeMarkID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### prestige_system.prestige_common.PrestigeGrade._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prestige_system.prestige_common.PrestigeGrade", 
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

### prestige_system.prestige_common.PrestigeGrade._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PrestigeGrade object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "prestige_system.prestige_common.PrestigeGrade", 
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

### prestige_system.prestige_common.PrestigeGrade._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PrestigeGrade object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "prestige_system.prestige_common.PrestigeGrade", 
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

### prestige_system.prestige_common.PrestigeGrade.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

### prestige_system.prestige_common.PrestigeGrade.main

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

### prestige_system.prestige_common.PrestigeGrade.prestigeMarkID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

### prestige_system.prestige_common.computePrestigeCache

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
    "filename": "scripts/common/prestige_system/__init__.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### prestige_system.prestige_common.getCache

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
    "filename": "scripts/common/prestige_system/__init__.py", 
    "first_line": 24, 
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

- prestige_system.prestige_common.PrestigeConfig — DECLARES_METHOD → prestige_system.prestige_common.PrestigeConfig.getSortedGrades (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeConfig — DECLARES_METHOD → prestige_system.prestige_common.PrestigeConfig.getSortedMainGrades (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeConfig — DECLARES_METHOD → prestige_system.prestige_common.PrestigeConfig.getVehiclePoints (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeConfig — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeConfig.defaultMaxLevel (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeConfig.grades (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeConfig.isEnabled (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeConfig.prestigeCoefficient (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeConfig.prestigePoints (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- prestige_system.prestige_common.PrestigeGrade — DECLARES_METHOD → prestige_system.prestige_common.PrestigeGrade._asdict (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeGrade — DECLARES_METHOD → prestige_system.prestige_common.PrestigeGrade._make (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeGrade — DECLARES_METHOD → prestige_system.prestige_common.PrestigeGrade._replace (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeGrade — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeGrade.level (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeGrade — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeGrade.main (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeGrade — DECLARES_PROPERTY → prestige_system.prestige_common.PrestigeGrade.prestigeMarkID (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeGrade — INHERITS → __builtin__.tuple (Runtime class __bases__)
- prestige_system.prestige_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:29Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
