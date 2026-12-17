# items.params_utils runtime API

- Module: items.params_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:23Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### items.params_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AttributeModifier", 
    "IS_CGF_DUMP", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_LOAD_GLOSSARY", 
    "IS_WEB", 
    "OverheatGunParams", 
    "TemperatureGunParams", 
    "absolute_import", 
    "convertModifiersList", 
    "division", 
    "extractModifier", 
    "getHeatedAimingTime", 
    "getHeatedShotDispersion", 
    "getTemperatureModifier", 
    "getTemperatureRateOfFire", 
    "namedtuple", 
    "round_py2_style", 
    "typing"
  ]
}

### items.params_utils.AttributeModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AttributeModifier(name, value, opType)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "opType", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.params_utils.AttributeModifier._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.AttributeModifier", 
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

### items.params_utils.AttributeModifier._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AttributeModifier object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.params_utils.AttributeModifier", 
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

### items.params_utils.AttributeModifier._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AttributeModifier object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.params_utils.AttributeModifier", 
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

### items.params_utils.AttributeModifier.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.AttributeModifier"
}

### items.params_utils.AttributeModifier.opType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.AttributeModifier"
}

### items.params_utils.AttributeModifier.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.AttributeModifier"
}

### items.params_utils.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.params_utils.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.params_utils.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.params_utils.IS_LOAD_GLOSSARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.params_utils.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.params_utils.OverheatGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingPerSecFactor", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "tempOverheatOffThreshold", 
    "tempOverheatOnThreshold", 
    "tempOverheatWarnThreshold"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.params_utils.OverheatGunParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.OverheatGunParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.OverheatGunParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.OverheatGunParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "readModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.OverheatGunParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.OverheatGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.OverheatGunParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.OverheatGunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.TemperatureGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "coolingDelay", 
    "coolingPerSec", 
    "getDefaultMechanicsMiscAttributes", 
    "heatingPerShot", 
    "maxTemperature", 
    "thermalStates"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.params_utils.TemperatureGunParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.TemperatureGunParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.TemperatureGunParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.TemperatureGunParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "section", 
      "readModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.TemperatureGunParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.params_utils.TemperatureGunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shared_components.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.TemperatureGunParams.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.params_utils.TemperatureGunParams"
}

### items.params_utils.convertModifiersList

- Kind: function
- Signature: (modifiersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modifiersList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.extractModifier

- Kind: function
- Signature: (modifiers, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modifiers", 
      "name"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.getHeatedAimingTime

- Kind: function
- Signature: (aimingTime, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "aimingTime", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.getHeatedShotDispersion

- Kind: function
- Signature: (shotDispersion, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shotDispersion", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.getTemperatureModifier

- Kind: function
- Signature: (descr, modifierName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "modifierName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.getTemperatureRateOfFire

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "isVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.params_utils.namedtuple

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

### items.params_utils.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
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

- items.params_utils.AttributeModifier — DECLARES_METHOD → items.params_utils.AttributeModifier._asdict (Runtime class dictionary)
- items.params_utils.AttributeModifier — DECLARES_METHOD → items.params_utils.AttributeModifier._make (Runtime class dictionary)
- items.params_utils.AttributeModifier — DECLARES_METHOD → items.params_utils.AttributeModifier._replace (Runtime class dictionary)
- items.params_utils.AttributeModifier — DECLARES_PROPERTY → items.params_utils.AttributeModifier.name (Runtime property descriptor)
- items.params_utils.AttributeModifier — DECLARES_PROPERTY → items.params_utils.AttributeModifier.opType (Runtime property descriptor)
- items.params_utils.AttributeModifier — DECLARES_PROPERTY → items.params_utils.AttributeModifier.value (Runtime property descriptor)
- items.params_utils.AttributeModifier — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.params_utils.OverheatGunParams — DECLARES_METHOD → items.params_utils.OverheatGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.params_utils.OverheatGunParams — DECLARES_METHOD → items.params_utils.OverheatGunParams._readMechanicsParams (Runtime class dictionary)
- items.params_utils.OverheatGunParams — DECLARES_METHOD → items.params_utils.OverheatGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.params_utils.OverheatGunParams — DECLARES_METHOD → items.params_utils.OverheatGunParams.isActiveMechanics (Runtime class dictionary)
- items.params_utils.OverheatGunParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.params_utils.TemperatureGunParams — DECLARES_METHOD → items.params_utils.TemperatureGunParams._applyMechanicsAttrs (Runtime class dictionary)
- items.params_utils.TemperatureGunParams — DECLARES_METHOD → items.params_utils.TemperatureGunParams._readMechanicsParams (Runtime class dictionary)
- items.params_utils.TemperatureGunParams — DECLARES_METHOD → items.params_utils.TemperatureGunParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.params_utils.TemperatureGunParams — DECLARES_PROPERTY → items.params_utils.TemperatureGunParams.maxTemperature (Runtime property descriptor)
- items.params_utils.TemperatureGunParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.params_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:23Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 18 relationships.
