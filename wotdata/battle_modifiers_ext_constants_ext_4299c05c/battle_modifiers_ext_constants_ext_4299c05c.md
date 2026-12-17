# battle_modifiers_ext.constants_ext runtime API

- Module: battle_modifiers_ext.constants_ext
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:39Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.constants_ext

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BATTLE_LOG_SHELL_TYPES", 
    "BATTLE_MODIFIERS_DIR", 
    "BATTLE_MODIFIERS_XML", 
    "BATTLE_PARAMS_XML_PATH", 
    "Caliber", 
    "ClientDomain", 
    "DEBUG_MODIFIERS", 
    "DataType", 
    "ERROR_TEMPLATE", 
    "FAKE_PARAM_NAME", 
    "GameplayImpact", 
    "GunCaliber", 
    "IS_DEVELOPMENT", 
    "MAX_CONSTANTS_CACHE_LAYER_COUNT", 
    "MAX_VEHICLE_CACHE_LAYER_COUNT", 
    "ModifierDomain", 
    "ModifierRestriction", 
    "ModifiersWithRemapping", 
    "NodeType", 
    "OrderedDict", 
    "PhysicalType", 
    "REMAPPING_XML_PATH", 
    "RemappingConditionNames", 
    "RemappingNames", 
    "SHELL_TYPES", 
    "ShellCaliber", 
    "ShellKind", 
    "USE_CONSTANTS_CACHE", 
    "USE_VEHICLE_CACHE", 
    "UseType", 
    "absolute_import", 
    "iteritems", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getIndex

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getShellType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getType

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.BATTLE_MODIFIERS_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.constants_ext.BATTLE_MODIFIERS_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.constants_ext.BATTLE_PARAMS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.constants_ext.Caliber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTO", 
    "HUGE", 
    "LARGE", 
    "MAIN", 
    "MEDIUM", 
    "NAME_TO_CALIBER", 
    "SMALL", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.Caliber.get

- Kind: method
- Signature: (cls, targetCaliber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.Caliber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "targetCaliber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/constants_ext.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.ClientDomain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ACCURACY", 
    "ALL", 
    "ARMOR_PIERCING", 
    "BATTLE_PARAMS", 
    "CONCEALMENT", 
    "DAMAGE_DEALING", 
    "MOBILITY", 
    "RANDOMIZATION", 
    "SUSTAINING", 
    "UNDEFINED", 
    "VISIBILITY", 
    "VITALITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.DEBUG_MODIFIERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.constants_ext.DataType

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

### battle_modifiers_ext.constants_ext.ERROR_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.constants_ext.FAKE_PARAM_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.constants_ext.GameplayImpact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.GunCaliber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME_TO_CALIBER"
  ], 
  "bases": [
    "battle_modifiers_ext.constants_ext.Caliber"
  ]
}

### battle_modifiers_ext.constants_ext.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.constants_ext.MAX_CONSTANTS_CACHE_LAYER_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.constants_ext.MAX_VEHICLE_CACHE_LAYER_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_modifiers_ext.constants_ext.ModifierDomain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "COMMON", 
    "CONSTANTS", 
    "DEFAULT", 
    "ENGINE", 
    "FAKE", 
    "GUN", 
    "GUN_COMPONENTS", 
    "HULL", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "PHYSICS", 
    "RADIO", 
    "SHELL", 
    "SHELL_COMPONENTS", 
    "SHELL_TYPE", 
    "SHOT", 
    "SHOT_COMPONENTS", 
    "TURRET", 
    "TURRET_COMPONENTS", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEH_TYPE", 
    "VEH_TYPE_COMPONENTS", 
    "VSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.ModifierRestriction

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

### battle_modifiers_ext.constants_ext.ModifiersWithRemapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "EXHAUST_EFFECTS", 
    "GUN_EFFECTS", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SOUND_NOTIFICATIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.NodeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ROOT", 
    "SHELL", 
    "SUPPORTED_DOMAINS", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### battle_modifiers_ext.constants_ext.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_modifiers_ext.constants_ext.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.PhysicalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "DEGREES", 
    "DEGREES_PER_SECOND", 
    "DEVIATION", 
    "HIT_POINTS", 
    "HORSEPOWER", 
    "ID_TO_NAME", 
    "KILOMETERS_PER_HOUR", 
    "LOGIC", 
    "METERS", 
    "METERS_PER_SECOND", 
    "METER_PER_SECOND_SQUARED", 
    "MILLIMETERS", 
    "MINUTES", 
    "NAMES", 
    "NAME_TO_ID", 
    "PROBABILITY", 
    "RADIANS", 
    "RADIANS_PER_SECOND", 
    "SECONDS", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.REMAPPING_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.constants_ext.RemappingConditionNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "GUN_CALIBER", 
    "GUN_NAME", 
    "NATION", 
    "OUTFIT", 
    "REMAPPING_NAME", 
    "SHELL_CALIBER", 
    "SHELL_KIND", 
    "SHELL_SHOTS_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.RemappingNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "FEP_FALL_TANKS", 
    "TEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.ShellCaliber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME_TO_CALIBER"
  ], 
  "bases": [
    "battle_modifiers_ext.constants_ext.Caliber"
  ]
}

### battle_modifiers_ext.constants_ext.ShellKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL_IMPROVED", 
    "ALL_KEY", 
    "ALL_REGULAR", 
    "IMPROVED_POSTFIX", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.constants_ext.ShellKind.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.constants_ext.ShellKind", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/constants_ext.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.constants_ext.USE_CONSTANTS_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.constants_ext.USE_VEHICLE_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.constants_ext.UseType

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

### battle_modifiers_ext.constants_ext.iteritems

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

### battle_modifiers_ext.constants_ext.viewitems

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

### battle_modifiers_ext.constants_ext.viewvalues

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
    "first_line": 296, 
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

- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES — INHERITS → enum.IntEnum (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.Caliber — DECLARES_METHOD → battle_modifiers_ext.constants_ext.Caliber.get (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.Caliber — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ClientDomain — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.DataType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.GameplayImpact — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.GunCaliber — INHERITS → battle_modifiers_ext.constants_ext.Caliber (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ModifierDomain — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ModifierRestriction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ModifiersWithRemapping — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.NodeType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.clear (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.copy (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.fromkeys (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.items (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.iteritems (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.iterkeys (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.itervalues (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.keys (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.move_to_end (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.pop (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.popitem (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.setdefault (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.update (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.constants_ext.OrderedDict.values (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.PhysicalType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.RemappingConditionNames — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.RemappingNames — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ShellCaliber — INHERITS → battle_modifiers_ext.constants_ext.Caliber (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ShellKind — DECLARES_METHOD → battle_modifiers_ext.constants_ext.ShellKind.get (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.ShellKind — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.UseType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:39Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 39 relationships.
