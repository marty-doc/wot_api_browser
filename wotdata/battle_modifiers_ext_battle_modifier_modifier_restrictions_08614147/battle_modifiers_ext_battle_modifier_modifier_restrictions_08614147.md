# battle_modifiers_ext.battle_modifier.modifier_restrictions runtime API

- Module: battle_modifiers_ext.battle_modifier.modifier_restrictions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:37Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.battle_modifier.modifier_restrictions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Any", 
    "DataType", 
    "DataTypeValidator", 
    "Dict", 
    "IModifierValidator", 
    "IValueLimiter", 
    "IValueValidator", 
    "MaxLimiter", 
    "MaxValidator", 
    "MinLimiter", 
    "MinMaxLimiter", 
    "MinValidator", 
    "ModifierRestriction", 
    "Optional", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "UseType", 
    "UseTypeValidator", 
    "absolute_import", 
    "g_modifierValidators", 
    "getValueLimiter", 
    "modifier_readers", 
    "readRestrictions", 
    "viewitems"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DICT", 
    "FLOAT", 
    "HASHABLE_DICT", 
    "HASHABLE_TYPES", 
    "ID_TO_NAME", 
    "INT", 
    "NAMES", 
    "NAME_TO_ID", 
    "STRING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_readConfig", 
    "_validate"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._readConfig

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._validate

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict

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

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorMessage", 
    "_readConfig", 
    "_validate", 
    "arg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._errorMessage

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._readConfig

- Kind: method
- Signature: (self, config, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._validate

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter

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

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_readConfig", 
    "_validate", 
    "_validateValue"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._readConfig

- Kind: method
- Signature: (self, config, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validate

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validateValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxLimiter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_MaxLimiter__max"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorMessage", 
    "_validateValue"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._errorMessage

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._validateValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinLimiter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_MinLimiter__min"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinMaxLimiter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MinMaxLimiter__max", 
    "_MinMaxLimiter__min"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorMessage", 
    "_validateValue"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._errorMessage

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._validateValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.ModifierRestriction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ID_TO_NAME", 
    "LIMITS", 
    "MAX", 
    "MIN", 
    "NAMES", 
    "NAME_TO_ID", 
    "USE_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Set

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

### battle_modifiers_ext.battle_modifier.modifier_restrictions.SoftException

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

### battle_modifiers_ext.battle_modifier.modifier_restrictions.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple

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
    "__builtin__.tuple"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Type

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
    "typing.Generic"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "ALL_WITH_UNDEFINED", 
    "DIMENSIONAL_TYPES", 
    "ID_TO_NAME", 
    "MUL", 
    "NAMES", 
    "NAME_TO_ID", 
    "NON_DIMENSIONAL_TYPES", 
    "UNDEFINED", 
    "VAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorMessage", 
    "_readConfig", 
    "_validate"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
  ]
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._errorMessage

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._readConfig

- Kind: method
- Signature: (self, config, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._validate

- Kind: method
- Signature: (self, modificationNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationNode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.getValueLimiter

- Kind: function
- Signature: (minValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "minValue", 
      "maxValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.readRestrictions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "config", 
      "paramId", 
      "allowedRestrictions"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifier.modifier_restrictions.viewitems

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

- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validateValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxLimiter — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._validateValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinLimiter — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinMaxLimiter — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._validateValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.ModifierRestriction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Type — INHERITS → typing.Generic (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator — DECLARES_METHOD → battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator — INHERITS → battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions — IMPORTS → battle_modifiers_ext.battle_modifier.modifier_readers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:37Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 36 relationships.
