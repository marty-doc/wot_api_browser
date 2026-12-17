# achievements20.cache runtime API

- Module: achievements20.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:39Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### achievements20.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "ALLOWED_ACHIEVEMENT_TYPES", 
    "ALLOWED_CONDITIONS_BY_ACHIEVEMENT_TYPE", 
    "ALLOWED_CUSTOMIZATION_TAGS", 
    "Achievement", 
    "Any", 
    "CUSTOMIZATION_ACHIEVEMENTS_DEPENDENCIES", 
    "CUSTOMIZATION_ACHIEVEMENTS_POP_UPS", 
    "CustomizationType", 
    "DEPRECATED_BONUSES", 
    "Dict", 
    "Enum", 
    "INDICES", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ITEM_CONDITION_KEYS", 
    "ITEM_FILTER_CONDITION_KEYS", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "IconPositions", 
    "IconSizeMap", 
    "Iterable", 
    "List", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "NAMES", 
    "Optional", 
    "ProgressiveTypes", 
    "ROOT_ACHIEVEMENT_IDS", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "UIConfigFields", 
    "Union", 
    "VEHICLE_ACHIEVEMENTS_DEPENDENCIES", 
    "VEHICLE_ACHIEVEMENTS_POP_UPS", 
    "VEHICLE_FILTER_CONDITION_KEYS", 
    "_CONFIG_FILE", 
    "_VALID_ICON_POSITIONS", 
    "_VALID_ICON_SIZE_MAPS", 
    "_VALID_PROGRESSIVE_TYPES", 
    "_VALID_UI_CONFIG_KEYS", 
    "_processAchievementDependency", 
    "_readConfig", 
    "absolute_import", 
    "g_cache", 
    "getCache", 
    "getCustomizationItem", 
    "getHelperCache", 
    "getSupportedBonuses", 
    "init", 
    "parseIntCompactDescr", 
    "partial", 
    "readBonusSection", 
    "rmgr", 
    "singleton", 
    "time", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### achievements20.cache.Achievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getActiveStage", 
    "getAllBonuses", 
    "getCurrentDataFromDossier", 
    "getID", 
    "getOwnScore", 
    "getStageBonusByValue", 
    "getStagePointsByValue", 
    "getStageValue", 
    "getType", 
    "initializeValueInDossier", 
    "isAchievedByUnlock", 
    "isAchievementCompleted", 
    "isAnyStageCompleted", 
    "updateValueInDossier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### achievements20.cache.Achievement.getActiveStage

- Kind: method
- Signature: (self, currentValue, currentStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentValue", 
      "currentStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getAllBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getCurrentDataFromDossier

- Kind: method
- Signature: (self, dossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getOwnScore

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getStageBonusByValue

- Kind: method
- Signature: (self, currentStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getStagePointsByValue

- Kind: method
- Signature: (self, currentStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getStageValue

- Kind: method
- Signature: (self, stage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.initializeValueInDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "currentValue", 
      "currentStage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.isAchievedByUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.isAchievementCompleted

- Kind: method
- Signature: (self, currentValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.isAnyStageCompleted

- Kind: method
- Signature: (currentStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currentStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.Achievement.updateValueInDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Achievement", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "currentValue", 
      "currentStage", 
      "currentTimestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### achievements20.cache.Dict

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

### achievements20.cache.Enum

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

### achievements20.cache.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.Enum", 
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

### achievements20.cache.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### achievements20.cache.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### achievements20.cache.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### achievements20.cache.IconPositions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTTOM", 
    "CENTER", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### achievements20.cache.IconSizeMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONAL_MISSIONS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### achievements20.cache.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### achievements20.cache.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### achievements20.cache.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### achievements20.cache.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### achievements20.cache.ProgressiveTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NOT_PROGRESSIVE", 
    "PROGRESSIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### achievements20.cache.Set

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

### achievements20.cache.SoftException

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

### achievements20.cache.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### achievements20.cache.UIConfigFields

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BACKGROUND", 
    "ICON_POSITION", 
    "ICON_SIZE_MAP", 
    "ORDER", 
    "STRING_KEY", 
    "THEME", 
    "TYPE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### achievements20.cache._CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### achievements20.cache._processAchievementDependency

- Kind: function
- Signature: (achievement, requiredAchievements, dossierDescr, dossierBlockDescr, key, value, prevValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "achievement", 
      "requiredAchievements", 
      "dossierDescr", 
      "dossierBlockDescr", 
      "key", 
      "value", 
      "prevValue"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/dependencies.py", 
    "first_line": 1455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache._readConfig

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
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.g_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_g_cache__data", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_g_cache__totalVehicleAchievement", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "achievements20.cache.g_cache"
}

### achievements20.cache.getCache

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
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.getCustomizationItem

- Kind: function
- Signature: (custType, custID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "custType", 
      "custID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.getHelperCache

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

### achievements20.cache.getSupportedBonuses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 1618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.init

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
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### achievements20.cache.readBonusSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bonusRange", 
      "section", 
      "eventType", 
      "checkLimit"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.rmgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### achievements20.cache.rmgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.rmgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.rmgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.cache.rmgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "recursive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.cache.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "time() -> floating point number\n\nReturn the current time in seconds since the Epoch.\nFractions of a second may be present if the system clock provides them.", 
    "kind": "native_callable"
  }
}

### achievements20.cache.viewitems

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

### achievements20.cache.viewvalues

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

### achievements20.cache.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getActiveStage (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getAllBonuses (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getCurrentDataFromDossier (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getID (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getOwnScore (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getStageBonusByValue (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getStagePointsByValue (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getStageValue (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.getType (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.initializeValueInDossier (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.isAchievedByUnlock (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.isAchievementCompleted (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.isAnyStageCompleted (Runtime class dictionary)
- achievements20.cache.Achievement — DECLARES_METHOD → achievements20.cache.Achievement.updateValueInDossier (Runtime class dictionary)
- achievements20.cache.Achievement — INHERITS → __builtin__.object (Runtime class __bases__)
- achievements20.cache.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- achievements20.cache.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- achievements20.cache.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- achievements20.cache.Enum — DECLARES_METHOD → achievements20.cache.Enum._convert (Runtime class dictionary)
- achievements20.cache.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- achievements20.cache.IconPositions — INHERITS → enum.Enum (Runtime class __bases__)
- achievements20.cache.IconSizeMap — INHERITS → enum.Enum (Runtime class __bases__)
- achievements20.cache.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- achievements20.cache.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- achievements20.cache.List — INHERITS → __builtin__.list (Runtime class __bases__)
- achievements20.cache.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- achievements20.cache.ProgressiveTypes — INHERITS → enum.Enum (Runtime class __bases__)
- achievements20.cache.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- achievements20.cache.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- achievements20.cache.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- achievements20.cache.UIConfigFields — INHERITS → enum.Enum (Runtime class __bases__)
- achievements20.cache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- achievements20.cache.rmgr — DECLARES_METHOD → achievements20.cache.rmgr.openSection (Runtime class dictionary)
- achievements20.cache.rmgr — DECLARES_METHOD → achievements20.cache.rmgr.purge (Runtime class dictionary)
- achievements20.cache.rmgr — INHERITS → __builtin__.object (Runtime class __bases__)
- achievements20.cache.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- achievements20.cache — EXPOSES_RUNTIME_INSTANCE → achievements20.cache.g_cache (Instance found in module global namespace)
- achievements20.cache — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- achievements20.cache — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:39Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 39 relationships.
