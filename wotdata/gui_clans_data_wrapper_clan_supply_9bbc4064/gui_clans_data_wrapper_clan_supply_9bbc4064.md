# gui.clans.data_wrapper.clan_supply runtime API

- Module: gui.clans.data_wrapper.clan_supply
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:43Z
- Symbols: 107
- Resources: 0

## Runtime symbols

### gui.clans.data_wrapper.clan_supply

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "CONDITIONS_TYPE", 
    "CONST_CONTAINER", 
    "CommonCondition", 
    "ConditionRuleType", 
    "ConditionSquadState", 
    "ConditionsInfo", 
    "DataNames", 
    "Dict", 
    "ExpCondition", 
    "FragsCondition", 
    "FullDamageCondition", 
    "List", 
    "NamedTuple", 
    "PointProgress", 
    "PointSettings", 
    "PointStatus", 
    "ProgressionProgress", 
    "ProgressionSettings", 
    "Quest", 
    "QuestStatus", 
    "QuestsInfo", 
    "SimpleCondition", 
    "TYPE_CHECKING", 
    "Union", 
    "WinCondition", 
    "_RULE_TYPE_TO_CLAZZ", 
    "_logger", 
    "_makeSimpleCondition", 
    "logging", 
    "makeQuestInfo", 
    "makeTupleByDict"
  ]
}

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.CommonCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonCondition(level_from, level_to)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "level_from", 
    "level_to"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.CommonCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition", 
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

### gui.clans.data_wrapper.clan_supply.CommonCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition", 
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

### gui.clans.data_wrapper.clan_supply.CommonCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition", 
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

### gui.clans.data_wrapper.clan_supply.CommonCondition.level_from

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition"
}

### gui.clans.data_wrapper.clan_supply.CommonCondition.level_to

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition"
}

### gui.clans.data_wrapper.clan_supply.ConditionRuleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EXP", 
    "FRAGS", 
    "FULL_DAMAGE", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.data_wrapper.clan_supply.ConditionSquadState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DETACHMENT", 
    "PLATOON", 
    "SOLO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.data_wrapper.clan_supply.ConditionsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ConditionsInfo(main, alternative, common)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "alternative", 
    "common", 
    "main"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.ConditionsInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo", 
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

### gui.clans.data_wrapper.clan_supply.ConditionsInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ConditionsInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo", 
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

### gui.clans.data_wrapper.clan_supply.ConditionsInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ConditionsInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo", 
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

### gui.clans.data_wrapper.clan_supply.ConditionsInfo.alternative

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

### gui.clans.data_wrapper.clan_supply.ConditionsInfo.common

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

### gui.clans.data_wrapper.clan_supply.ConditionsInfo.main

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

### gui.clans.data_wrapper.clan_supply.DataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.data_wrapper.clan_supply.Dict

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

### gui.clans.data_wrapper.clan_supply.ExpCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExpCondition(type, exp_earned)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "exp_earned", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.ExpCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition", 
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

### gui.clans.data_wrapper.clan_supply.ExpCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExpCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition", 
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

### gui.clans.data_wrapper.clan_supply.ExpCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExpCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition", 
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

### gui.clans.data_wrapper.clan_supply.ExpCondition.exp_earned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition"
}

### gui.clans.data_wrapper.clan_supply.ExpCondition.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition"
}

### gui.clans.data_wrapper.clan_supply.FragsCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FragsCondition(type, frags_count)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "frags_count", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.FragsCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition", 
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

### gui.clans.data_wrapper.clan_supply.FragsCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FragsCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition", 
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

### gui.clans.data_wrapper.clan_supply.FragsCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FragsCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition", 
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

### gui.clans.data_wrapper.clan_supply.FragsCondition.frags_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition"
}

### gui.clans.data_wrapper.clan_supply.FragsCondition.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition"
}

### gui.clans.data_wrapper.clan_supply.FullDamageCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FullDamageCondition(type, full_damage)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "full_damage", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.FullDamageCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition", 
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

### gui.clans.data_wrapper.clan_supply.FullDamageCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FullDamageCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition", 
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

### gui.clans.data_wrapper.clan_supply.FullDamageCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FullDamageCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition", 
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

### gui.clans.data_wrapper.clan_supply.FullDamageCondition.full_damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition"
}

### gui.clans.data_wrapper.clan_supply.FullDamageCondition.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition"
}

### gui.clans.data_wrapper.clan_supply.List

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

### gui.clans.data_wrapper.clan_supply.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.PointProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PointSettings(status,)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.PointProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress", 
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

### gui.clans.data_wrapper.clan_supply.PointProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PointSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress", 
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

### gui.clans.data_wrapper.clan_supply.PointProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PointSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress", 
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

### gui.clans.data_wrapper.clan_supply.PointProgress.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress"
}

### gui.clans.data_wrapper.clan_supply.PointSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PointSettings(is_elite, price, rewards)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "is_elite", 
    "price", 
    "rewards"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.PointSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings", 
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

### gui.clans.data_wrapper.clan_supply.PointSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PointSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings", 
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

### gui.clans.data_wrapper.clan_supply.PointSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PointSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings", 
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

### gui.clans.data_wrapper.clan_supply.PointSettings.is_elite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

### gui.clans.data_wrapper.clan_supply.PointSettings.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

### gui.clans.data_wrapper.clan_supply.PointSettings.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

### gui.clans.data_wrapper.clan_supply.PointStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AVAILABLE", 
    "PURCHASED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.data_wrapper.clan_supply.ProgressionProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProgressionProgress(last_purchased, points)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "last_purchased", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.ProgressionProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress", 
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

### gui.clans.data_wrapper.clan_supply.ProgressionProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProgressionProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress", 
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

### gui.clans.data_wrapper.clan_supply.ProgressionProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProgressionProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress", 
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

### gui.clans.data_wrapper.clan_supply.ProgressionProgress.last_purchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress"
}

### gui.clans.data_wrapper.clan_supply.ProgressionProgress.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress"
}

### gui.clans.data_wrapper.clan_supply.ProgressionSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProgressionSettings(enabled, points)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.ProgressionSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings", 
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

### gui.clans.data_wrapper.clan_supply.ProgressionSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProgressionSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings", 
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

### gui.clans.data_wrapper.clan_supply.ProgressionSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProgressionSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings", 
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

### gui.clans.data_wrapper.clan_supply.ProgressionSettings.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings"
}

### gui.clans.data_wrapper.clan_supply.ProgressionSettings.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings"
}

### gui.clans.data_wrapper.clan_supply.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Quest(name, level, current_progress, required_progress, status, conditions, rewards)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditions", 
    "current_progress", 
    "level", 
    "name", 
    "required_progress", 
    "rewards", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.Quest._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest", 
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

### gui.clans.data_wrapper.clan_supply.Quest._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Quest object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest", 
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

### gui.clans.data_wrapper.clan_supply.Quest._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Quest object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest", 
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

### gui.clans.data_wrapper.clan_supply.Quest.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

### gui.clans.data_wrapper.clan_supply.Quest.current_progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

### gui.clans.data_wrapper.clan_supply.Quest.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

### gui.clans.data_wrapper.clan_supply.Quest.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

### gui.clans.data_wrapper.clan_supply.Quest.required_progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

### gui.clans.data_wrapper.clan_supply.Quest.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

### gui.clans.data_wrapper.clan_supply.Quest.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

### gui.clans.data_wrapper.clan_supply.QuestStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.data_wrapper.clan_supply.QuestsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

QuestsInfo(enabled, cycle_end, cycle_duration, previous_rewards, quests)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "cycle_duration", 
    "cycle_end", 
    "enabled", 
    "previous_rewards", 
    "quests"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.QuestsInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo", 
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

### gui.clans.data_wrapper.clan_supply.QuestsInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new QuestsInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo", 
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

### gui.clans.data_wrapper.clan_supply.QuestsInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new QuestsInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo", 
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

### gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

### gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_end

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

### gui.clans.data_wrapper.clan_supply.QuestsInfo.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

### gui.clans.data_wrapper.clan_supply.QuestsInfo.previous_rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

### gui.clans.data_wrapper.clan_supply.QuestsInfo.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

### gui.clans.data_wrapper.clan_supply.SimpleCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SimpleCondition(rule, squad_states)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "rule", 
    "squad_states"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.SimpleCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition", 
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

### gui.clans.data_wrapper.clan_supply.SimpleCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SimpleCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition", 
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

### gui.clans.data_wrapper.clan_supply.SimpleCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SimpleCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition", 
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

### gui.clans.data_wrapper.clan_supply.SimpleCondition.rule

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition"
}

### gui.clans.data_wrapper.clan_supply.SimpleCondition.squad_states

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition"
}

### gui.clans.data_wrapper.clan_supply.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.clans.data_wrapper.clan_supply.WinCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WinCondition(type,)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.data_wrapper.clan_supply.WinCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition", 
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

### gui.clans.data_wrapper.clan_supply.WinCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WinCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition", 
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

### gui.clans.data_wrapper.clan_supply.WinCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WinCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition", 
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

### gui.clans.data_wrapper.clan_supply.WinCondition.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition"
}

### gui.clans.data_wrapper.clan_supply._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.clans.data_wrapper.clan_supply._makeSimpleCondition

- Kind: function
- Signature: (conditionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditionData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/clan_supply.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.makeQuestInfo

- Kind: function
- Signature: (incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/clan_supply.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.data_wrapper.clan_supply.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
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

- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.CommonCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CommonCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CommonCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CommonCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CommonCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.CommonCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CommonCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.CommonCondition.level_from (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.CommonCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.CommonCondition.level_to (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.CommonCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ConditionRuleType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ConditionSquadState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ConditionsInfo._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ConditionsInfo._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ConditionsInfo._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ConditionsInfo.alternative (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ConditionsInfo.common (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ConditionsInfo.main (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.DataNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ExpCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ExpCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ExpCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ExpCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ExpCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ExpCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ExpCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ExpCondition.exp_earned (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ExpCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ExpCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ExpCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.FragsCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.FragsCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FragsCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.FragsCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FragsCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.FragsCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FragsCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.FragsCondition.frags_count (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.FragsCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.FragsCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.FragsCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.FullDamageCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.FullDamageCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.FullDamageCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.FullDamageCondition.full_damage (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.FullDamageCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.PointProgress — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.PointProgress._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointProgress — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.PointProgress._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointProgress — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.PointProgress._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointProgress — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.PointProgress.status (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.PointSettings — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.PointSettings._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointSettings — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.PointSettings._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointSettings — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.PointSettings._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointSettings — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.PointSettings.is_elite (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointSettings — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.PointSettings.price (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointSettings — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.PointSettings.rewards (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.PointStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ProgressionProgress._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ProgressionProgress._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ProgressionProgress._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ProgressionProgress.last_purchased (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ProgressionProgress.points (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ProgressionSettings._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ProgressionSettings._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.ProgressionSettings._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ProgressionSettings.enabled (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.ProgressionSettings.points (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.QuestStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.QuestsInfo._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.QuestsInfo._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.QuestsInfo._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_duration (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_end (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.QuestsInfo.enabled (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.QuestsInfo.previous_rewards (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.QuestsInfo.quests (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.Quest._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.Quest._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.Quest._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.Quest.conditions (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.Quest.current_progress (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.Quest.level (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.Quest.name (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.Quest.required_progress (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.Quest.rewards (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.Quest.status (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.SimpleCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.SimpleCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.SimpleCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.SimpleCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.SimpleCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.SimpleCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.SimpleCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.SimpleCondition.rule (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.SimpleCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.SimpleCondition.squad_states (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.SimpleCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.WinCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.WinCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.WinCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.WinCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.WinCondition — DECLARES_METHOD → gui.clans.data_wrapper.clan_supply.WinCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.WinCondition — DECLARES_PROPERTY → gui.clans.data_wrapper.clan_supply.WinCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.WinCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.clans.data_wrapper.clan_supply — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:43Z | runtime_introspection | Read-only REPL inventory: 107 symbols and 104 relationships.
